"""
Customer Service Agent Workflow with LangGraph
Handles customer queries with context retrieval and escalation
"""
from typing import TypedDict, List, Dict, Any, Optional
from langgraph.graph import StateGraph, END
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
import structlog

from config.free_ai_config import get_ai_config, LLMProvider, EmbeddingProvider

logger = structlog.get_logger()


class CustomerServiceState(TypedDict):
    user_id: str
    session_id: str
    query: str
    intent: Optional[str]
    sentiment: Optional[str]
    context: List[str]
    response: Optional[str]
    needs_escalation: bool
    escalation_reason: Optional[str]
    conversation_history: List[Dict[str, str]]
    current_step: str


class CustomerServiceWorkflow:
    """
    LangGraph workflow for customer service
    
    Steps:
    1. Intent Classification
    2. Sentiment Analysis
    3. Context Retrieval (RAG)
    4. Response Generation
    5. Escalation Check
    """
    
    def __init__(self):
        self.ai_config = get_ai_config()
        self.workflow = self._build_workflow()
        
        # Banking knowledge base (simplified - load from files in production)
        self.system_prompt = """You are a helpful banking AI assistant. You help customers with:
- Account inquiries and balance checks
- UPI payment issues and troubleshooting
- Loan information and eligibility
- Credit card queries and applications
- General banking questions

Guidelines:
- Be polite, professional, and concise
- Use simple language
- If you don't know something, be honest
- Escalate complex issues to human agents
- Never ask for sensitive information like passwords or PINs
"""
    
    def _build_workflow(self) -> StateGraph:
        """Build the LangGraph workflow"""
        workflow = StateGraph(CustomerServiceState)
        
        # Add nodes
        workflow.add_node("classify_intent", self.classify_intent_node)
        workflow.add_node("analyze_sentiment", self.analyze_sentiment_node)
        workflow.add_node("retrieve_context", self.retrieve_context_node)
        workflow.add_node("generate_response", self.generate_response_node)
        workflow.add_node("check_escalation", self.check_escalation_node)
        
        # Define edges
        workflow.set_entry_point("classify_intent")
        workflow.add_edge("classify_intent", "analyze_sentiment")
        workflow.add_edge("analyze_sentiment", "retrieve_context")
        workflow.add_edge("retrieve_context", "generate_response")
        workflow.add_edge("generate_response", "check_escalation")
        
        # Conditional routing based on escalation
        workflow.add_conditional_edges(
            "check_escalation",
            self.should_escalate,
            {
                "escalate": END,
                "continue": END
            }
        )
        
        return workflow.compile()
    
    def classify_intent_node(self, state: CustomerServiceState) -> CustomerServiceState:
        """Classify user intent"""
        logger.info("classify_intent_node", user_id=state["user_id"])
        
        try:
            # Use fast local model for intent classification
            llm = self.ai_config.get_llm(LLMProvider.OLLAMA)
            
            intent_prompt = f"""Classify the intent of this customer query into ONE of these categories:
- ACCOUNT_INQUIRY (balance, transactions, account details)
- UPI_ISSUE (payment failed, UPI problems)
- LOAN_QUERY (loan eligibility, application, EMI)
- CARD_QUERY (credit card, debit card questions)
- COMPLAINT (service complaint, fraud report)
- GENERAL (other banking questions)

Query: {state['query']}

Respond with ONLY the category name."""
            
            response = llm.invoke(intent_prompt)
            intent = response.content.strip()
            
            state["intent"] = intent
            state["current_step"] = "classify_intent"
            logger.info("intent_classified", intent=intent)
            
        except Exception as e:
            logger.error("intent_classification_error", error=str(e))
            state["intent"] = "GENERAL"
        
        return state
    
    def analyze_sentiment_node(self, state: CustomerServiceState) -> CustomerServiceState:
        """Analyze sentiment of the query"""
        logger.info("analyze_sentiment_node", user_id=state["user_id"])
        
        try:
            llm = self.ai_config.get_llm(LLMProvider.OLLAMA)
            
            sentiment_prompt = f"""Analyze the sentiment of this customer query.
Respond with ONE word: POSITIVE, NEUTRAL, or NEGATIVE

Query: {state['query']}

Sentiment:"""
            
            response = llm.invoke(sentiment_prompt)
            sentiment = response.content.strip().upper()
            
            if sentiment not in ["POSITIVE", "NEUTRAL", "NEGATIVE"]:
                sentiment = "NEUTRAL"
            
            state["sentiment"] = sentiment
            state["current_step"] = "analyze_sentiment"
            logger.info("sentiment_analyzed", sentiment=sentiment)
            
        except Exception as e:
            logger.error("sentiment_analysis_error", error=str(e))
            state["sentiment"] = "NEUTRAL"
        
        return state
    
    def retrieve_context_node(self, state: CustomerServiceState) -> CustomerServiceState:
        """Retrieve relevant context from knowledge base"""
        logger.info("retrieve_context_node", intent=state["intent"])
        
        try:
            # Get vector store
            vector_store = self.ai_config.get_vector_store(
                collection_name="banking_knowledge",
                embedding_provider=EmbeddingProvider.NVIDIA
            )
            
            # Search for relevant documents
            results = vector_store.similarity_search(
                state["query"],
                k=3
            )
            
            context = [doc.page_content for doc in results]
            state["context"] = context
            state["current_step"] = "retrieve_context"
            logger.info("context_retrieved", num_docs=len(context))
            
        except Exception as e:
            logger.error("context_retrieval_error", error=str(e))
            state["context"] = []
        
        return state
    
    def generate_response_node(self, state: CustomerServiceState) -> CustomerServiceState:
        """Generate response using retrieved context"""
        logger.info("generate_response_node", user_id=state["user_id"])
        
        try:
            # Use appropriate LLM based on complexity
            complexity = "complex" if state["intent"] in ["COMPLAINT", "LOAN_QUERY"] else "simple"
            llm = self.ai_config.get_smart_llm(complexity=complexity)
            
            # Build context-aware prompt
            context_str = "\n\n".join(state["context"]) if state["context"] else "No additional context available"
            
            # Include conversation history
            history_str = ""
            if state["conversation_history"]:
                history_str = "\n\nConversation history:\n"
                for msg in state["conversation_history"][-3:]:  # Last 3 messages
                    history_str += f"{msg['role']}: {msg['content']}\n"
            
            prompt = f"""{self.system_prompt}

Intent: {state['intent']}
Sentiment: {state['sentiment']}

Relevant information:
{context_str}
{history_str}

Customer query: {state['query']}

Your response:"""
            
            response = llm.invoke(prompt)
            state["response"] = response.content.strip()
            state["current_step"] = "generate_response"
            logger.info("response_generated", length=len(state["response"]))
            
        except Exception as e:
            logger.error("response_generation_error", error=str(e))
            state["response"] = "I apologize, but I'm having trouble processing your request. Please try again or contact our support team."
        
        return state
    
    def check_escalation_node(self, state: CustomerServiceState) -> CustomerServiceState:
        """Check if query needs escalation to human agent"""
        logger.info("check_escalation_node", intent=state["intent"])
        
        try:
            # Auto-escalate for certain intents and sentiments
            auto_escalate_intents = ["COMPLAINT"]
            negative_sentiment = state["sentiment"] == "NEGATIVE"
            
            # Check for escalation keywords
            escalation_keywords = ["manager", "escalate", "complaint", "fraud", "legal"]
            has_escalation_keyword = any(kw in state["query"].lower() for kw in escalation_keywords)
            
            if state["intent"] in auto_escalate_intents:
                state["needs_escalation"] = True
                state["escalation_reason"] = f"Complaint detected: {state['intent']}"
            elif has_escalation_keyword:
                state["needs_escalation"] = True
                state["escalation_reason"] = "Customer requested escalation"
            elif negative_sentiment and state["intent"] in ["UPI_ISSUE", "ACCOUNT_INQUIRY"]:
                state["needs_escalation"] = True
                state["escalation_reason"] = "Negative sentiment on critical issue"
            else:
                state["needs_escalation"] = False
                state["escalation_reason"] = None
            
            state["current_step"] = "check_escalation"
            logger.info("escalation_check_complete", 
                       needs_escalation=state["needs_escalation"],
                       reason=state["escalation_reason"])
            
        except Exception as e:
            logger.error("escalation_check_error", error=str(e))
            state["needs_escalation"] = False
        
        return state
    
    def should_escalate(self, state: CustomerServiceState) -> str:
        """Determine routing based on escalation"""
        if state["needs_escalation"]:
            return "escalate"
        return "continue"
    
    async def handle_query(
        self,
        user_id: str,
        session_id: str,
        query: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> CustomerServiceState:
        """Handle a customer service query"""
        initial_state: CustomerServiceState = {
            "user_id": user_id,
            "session_id": session_id,
            "query": query,
            "intent": None,
            "sentiment": None,
            "context": [],
            "response": None,
            "needs_escalation": False,
            "escalation_reason": None,
            "conversation_history": conversation_history or [],
            "current_step": "init"
        }
        
        logger.info("starting_customer_service_query",
                   user_id=user_id,
                   session_id=session_id)
        
        # Execute workflow
        final_state = await self.workflow.ainvoke(initial_state)
        
        logger.info("customer_service_query_complete",
                   user_id=user_id,
                   intent=final_state["intent"],
                   sentiment=final_state["sentiment"],
                   needs_escalation=final_state["needs_escalation"])
        
        return final_state


# Factory function
def create_customer_service_workflow() -> CustomerServiceWorkflow:
    """Create and return customer service workflow"""
    return CustomerServiceWorkflow()
