"""
Document Processing Workflow with LangGraph
Handles OCR, classification, extraction, and vector indexing
"""
from typing import TypedDict, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage
import structlog

from config.free_ai_config import get_ai_config, LLMProvider, EmbeddingProvider

logger = structlog.get_logger()


# State definition for the workflow
class DocumentState(TypedDict):
    document_id: str
    document_type: Optional[str]
    raw_text: Optional[str]
    extracted_data: Optional[Dict[str, Any]]
    classification: Optional[str]
    classification_confidence: float
    vector_indexed: bool
    errors: List[str]
    current_step: str


class DocumentProcessingWorkflow:
    """
    LangGraph workflow for document processing
    
    Steps:
    1. OCR/Text Extraction
    2. Document Classification
    3. Information Extraction
    4. Validation
    5. Vector Indexing
    """
    
    def __init__(self):
        self.ai_config = get_ai_config()
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(DocumentState)
        
        # Add nodes
        workflow.add_node("extract_text", self.extract_text_node)
        workflow.add_node("classify", self.classify_document_node)
        workflow.add_node("extract_info", self.extract_information_node)
        workflow.add_node("validate", self.validate_data_node)
        workflow.add_node("index_vectors", self.index_vectors_node)
        
        # Define edges (workflow flow)
        workflow.set_entry_point("extract_text")
        workflow.add_edge("extract_text", "classify")
        workflow.add_edge("classify", "extract_info")
        workflow.add_edge("extract_info", "validate")
        
        # Conditional edge based on validation
        workflow.add_conditional_edges(
            "validate",
            self.should_index,
            {
                "index": "index_vectors",
                "end": END
            }
        )
        workflow.add_edge("index_vectors", END)
        
        return workflow.compile()
    
    # Node implementations
    def extract_text_node(self, state: DocumentState) -> DocumentState:
        """Extract text from document (OCR if needed)"""
        logger.info("extract_text_node", document_id=state["document_id"])
        
        try:
            # In production: Use Tesseract, AWS Textract, or Azure Document Intelligence
            # For now, simulate with placeholder
            raw_text = f"Sample document text for {state['document_id']}"
            
            state["raw_text"] = raw_text
            state["current_step"] = "extract_text"
            logger.info("text_extracted", length=len(raw_text))
            
        except Exception as e:
            logger.error("text_extraction_error", error=str(e))
            state["errors"].append(f"Text extraction failed: {str(e)}")
        
        return state
    
    def classify_document_node(self, state: DocumentState) -> DocumentState:
        """Classify document type using LLM"""
        logger.info("classify_document_node", document_id=state["document_id"])
        
        try:
            # Use local Ollama for privacy
            llm = self.ai_config.get_llm(LLMProvider.OLLAMA)
            
            classification_prompt = f"""Classify the following banking document into one of these categories:
- PAN_CARD
- AADHAAR_CARD
- BANK_STATEMENT
- SALARY_SLIP
- LOAN_APPLICATION
- CREDIT_REPORT
- UTILITY_BILL

Document text: {state['raw_text'][:500]}

Respond with ONLY the category name and confidence (0-1) in format: CATEGORY|CONFIDENCE
Example: PAN_CARD|0.95"""
            
            response = llm.invoke(classification_prompt)
            result = response.content.strip()
            
            # Parse response
            if "|" in result:
                category, confidence = result.split("|")
                state["classification"] = category.strip()
                state["classification_confidence"] = float(confidence.strip())
            else:
                state["classification"] = "UNKNOWN"
                state["classification_confidence"] = 0.0
            
            state["current_step"] = "classify"
            logger.info("document_classified", 
                       classification=state["classification"],
                       confidence=state["classification_confidence"])
            
        except Exception as e:
            logger.error("classification_error", error=str(e))
            state["errors"].append(f"Classification failed: {str(e)}")
            state["classification"] = "ERROR"
            state["classification_confidence"] = 0.0
        
        return state
    
    def extract_information_node(self, state: DocumentState) -> DocumentState:
        """Extract structured information based on document type"""
        logger.info("extract_information_node", 
                   document_type=state["classification"])
        
        try:
            # Use Groq for faster processing of complex extraction
            llm = self.ai_config.get_smart_llm(complexity="complex")
            
            extraction_prompts = {
                "PAN_CARD": "Extract: name, pan_number, date_of_birth, father_name",
                "AADHAAR_CARD": "Extract: name, aadhaar_number, address, date_of_birth, gender",
                "BANK_STATEMENT": "Extract: account_number, bank_name, period, opening_balance, closing_balance",
                "SALARY_SLIP": "Extract: employee_name, employee_id, gross_salary, net_salary, month, year",
                "LOAN_APPLICATION": "Extract: applicant_name, loan_amount, tenure, purpose, monthly_income"
            }
            
            doc_type = state["classification"]
            extraction_template = extraction_prompts.get(doc_type, "Extract all key information")
            
            extraction_prompt = f"""Extract information from this {doc_type} document.

{extraction_template}

Document text: {state['raw_text']}

Respond in JSON format. Example:
{{
  "name": "John Doe",
  "pan_number": "ABCDE1234F",
  "date_of_birth": "1990-01-15"
}}"""
            
            response = llm.invoke(extraction_prompt)
            
            # Parse JSON response (simplified - add proper parsing in production)
            import json
            try:
                extracted_data = json.loads(response.content)
            except:
                # Fallback if not valid JSON
                extracted_data = {"raw_response": response.content}
            
            state["extracted_data"] = extracted_data
            state["current_step"] = "extract_info"
            logger.info("information_extracted", fields=len(extracted_data))
            
        except Exception as e:
            logger.error("extraction_error", error=str(e))
            state["errors"].append(f"Information extraction failed: {str(e)}")
            state["extracted_data"] = {}
        
        return state
    
    def validate_data_node(self, state: DocumentState) -> DocumentState:
        """Validate extracted data"""
        logger.info("validate_data_node", document_id=state["document_id"])
        
        try:
            extracted_data = state.get("extracted_data", {})
            
            # Basic validation rules
            is_valid = True
            validation_errors = []
            
            # Check if we have data
            if not extracted_data or len(extracted_data) == 0:
                is_valid = False
                validation_errors.append("No data extracted")
            
            # Document-specific validation
            doc_type = state["classification"]
            
            if doc_type == "PAN_CARD":
                if "pan_number" in extracted_data:
                    pan = extracted_data["pan_number"]
                    if not (len(pan) == 10 and pan[:5].isalpha() and pan[5:9].isdigit()):
                        validation_errors.append("Invalid PAN format")
                        is_valid = False
            
            elif doc_type == "AADHAAR_CARD":
                if "aadhaar_number" in extracted_data:
                    aadhaar = extracted_data["aadhaar_number"].replace(" ", "")
                    if not (len(aadhaar) == 12 and aadhaar.isdigit()):
                        validation_errors.append("Invalid Aadhaar format")
                        is_valid = False
            
            if validation_errors:
                state["errors"].extend(validation_errors)
            
            state["current_step"] = "validate"
            logger.info("validation_complete", is_valid=is_valid)
            
        except Exception as e:
            logger.error("validation_error", error=str(e))
            state["errors"].append(f"Validation failed: {str(e)}")
        
        return state
    
    def index_vectors_node(self, state: DocumentState) -> DocumentState:
        """Index document in vector store for semantic search"""
        logger.info("index_vectors_node", document_id=state["document_id"])
        
        try:
            # Get vector store
            vector_store = self.ai_config.get_vector_store(
                collection_name="banking_documents",
                embedding_provider=EmbeddingProvider.NVIDIA
            )
            
            # Create document for indexing
            from langchain.schema import Document
            
            doc_text = state["raw_text"]
            metadata = {
                "document_id": state["document_id"],
                "document_type": state["classification"],
                "confidence": state["classification_confidence"],
                **state.get("extracted_data", {})
            }
            
            document = Document(page_content=doc_text, metadata=metadata)
            
            # Add to vector store
            vector_store.add_documents([document])
            
            state["vector_indexed"] = True
            state["current_step"] = "index_vectors"
            logger.info("vector_indexing_complete")
            
        except Exception as e:
            logger.error("vector_indexing_error", error=str(e))
            state["errors"].append(f"Vector indexing failed: {str(e)}")
            state["vector_indexed"] = False
        
        return state
    
    # Conditional routing
    def should_index(self, state: DocumentState) -> str:
        """Decide whether to index based on validation"""
        has_errors = len(state.get("errors", [])) > 0
        confidence = state.get("classification_confidence", 0.0)
        
        # Only index if no critical errors and confidence is high enough
        if not has_errors and confidence >= 0.7:
            return "index"
        else:
            logger.warning("skipping_indexing", 
                          errors=len(state.get("errors", [])),
                          confidence=confidence)
            return "end"
    
    async def process_document(self, document_id: str, document_type: Optional[str] = None) -> DocumentState:
        """Process a document through the complete workflow"""
        initial_state: DocumentState = {
            "document_id": document_id,
            "document_type": document_type,
            "raw_text": None,
            "extracted_data": None,
            "classification": None,
            "classification_confidence": 0.0,
            "vector_indexed": False,
            "errors": [],
            "current_step": "init"
        }
        
        logger.info("starting_document_processing", document_id=document_id)
        
        # Execute workflow
        final_state = await self.workflow.ainvoke(initial_state)
        
        logger.info("document_processing_complete",
                   document_id=document_id,
                   classification=final_state["classification"],
                   indexed=final_state["vector_indexed"],
                   errors=len(final_state["errors"]))
        
        return final_state


# Factory function
def create_document_workflow() -> DocumentProcessingWorkflow:
    """Create and return document processing workflow"""
    return DocumentProcessingWorkflow()
