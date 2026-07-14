# Banking AI Agents - LangGraph Workflows

## Overview

Production-grade AI agent workflows using **LangGraph** for multi-step reasoning, state management, and conditional routing. All workflows use the **100% FREE stack** (Ollama, Groq, NVIDIA NIM, Qdrant).

---

## 🤖 Available Workflows

### 1. Document Processing Workflow
**File**: `workflows/document_processing.py`

**Purpose**: End-to-end document processing with OCR, classification, extraction, and vector indexing

**Steps**:
1. **Text Extraction** - OCR/parse document
2. **Classification** - Identify document type (PAN, Aadhaar, Bank Statement, etc.)
3. **Information Extraction** - Extract structured data based on type
4. **Validation** - Verify extracted data integrity
5. **Vector Indexing** - Store in Qdrant for semantic search

**LLM Strategy**:
- Classification: Ollama (local, privacy)
- Extraction: Groq (cloud, complex parsing)
- Embeddings: NVIDIA NIM (FREE API)

**State Management**:
```python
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
```

**Conditional Routing**:
- If validation passes + confidence ≥ 0.7 → Index in vector store
- Otherwise → Skip indexing, return errors

**Usage**:
```python
from agents.workflows.document_processing import create_document_workflow

workflow = create_document_workflow()
result = await workflow.process_document(
    document_id="DOC-123",
    document_type="PAN_CARD"
)

print(f"Classification: {result['classification']}")
print(f"Confidence: {result['classification_confidence']}")
print(f"Extracted Data: {result['extracted_data']}")
print(f"Indexed: {result['vector_indexed']}")
```

---

### 2. Customer Service Workflow
**File**: `workflows/customer_service.py`

**Purpose**: Intelligent customer query handling with RAG, sentiment analysis, and escalation

**Steps**:
1. **Intent Classification** - Categorize query type
2. **Sentiment Analysis** - Detect customer emotion
3. **Context Retrieval** - RAG from knowledge base
4. **Response Generation** - Context-aware answer
5. **Escalation Check** - Route to human if needed

**Supported Intents**:
- `ACCOUNT_INQUIRY` - Balance, transactions
- `UPI_ISSUE` - Payment problems
- `LOAN_QUERY` - Loan information
- `CARD_QUERY` - Credit/debit cards
- `COMPLAINT` - Issues, fraud
- `GENERAL` - Other questions

**Sentiment Detection**:
- `POSITIVE` - Happy customer
- `NEUTRAL` - Standard query
- `NEGATIVE` - Frustrated/angry

**Escalation Logic**:
- Auto-escalate: Complaints
- Escalation keywords: "manager", "escalate", "fraud", "legal"
- Negative sentiment on critical issues

**LLM Strategy**:
- Intent/Sentiment: Ollama (fast, local)
- Response (simple): Ollama
- Response (complex): Groq
- Context retrieval: NVIDIA NIM embeddings

**State Management**:
```python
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
```

**Usage**:
```python
from agents.workflows.customer_service import create_customer_service_workflow

workflow = create_customer_service_workflow()
result = await workflow.handle_query(
    user_id="USER-123",
    session_id="SESSION-456",
    query="I can't complete my UPI payment",
    conversation_history=[]
)

print(f"Intent: {result['intent']}")
print(f"Sentiment: {result['sentiment']}")
print(f"Response: {result['response']}")
print(f"Escalate: {result['needs_escalation']}")
```

---

## 🔄 LangGraph Concepts

### State Management
Each workflow maintains typed state using `TypedDict`:
- Immutable state passing between nodes
- Type safety with Python typing
- Clear data flow visualization

### Nodes
Nodes are functions that process state:
```python
def process_node(state: StateType) -> StateType:
    # Process state
    state["field"] = "value"
    return state
```

### Edges
Define workflow flow:
```python
# Simple edge
workflow.add_edge("node_a", "node_b")

# Conditional edge
workflow.add_conditional_edges(
    "node_a",
    routing_function,
    {"path1": "node_b", "path2": "node_c"}
)
```

### Conditional Routing
Dynamic workflow paths based on state:
```python
def routing_function(state: StateType) -> str:
    if state["condition"]:
        return "path1"
    return "path2"
```

---

## 📊 Workflow Visualization

### Document Processing Flow
```
┌─────────────┐
│  Extract    │
│   Text      │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Classify   │
│  Document   │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Extract    │
│ Information │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Validate   │
│    Data     │
└─────┬───────┘
      │
      ▼
   [Valid?] ──Yes──> ┌──────────┐
      │              │  Index   │
      No             │ Vectors  │
      │              └──────────┘
      ▼
    [END]
```

### Customer Service Flow
```
┌─────────────┐
│  Classify   │
│   Intent    │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Analyze    │
│  Sentiment  │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Retrieve   │
│  Context    │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│  Generate   │
│  Response   │
└─────┬───────┘
      │
      ▼
┌─────────────┐
│    Check    │
│ Escalation  │
└─────┬───────┘
      │
      ▼
 [Escalate?] ──Yes──> [Human Agent]
      │
      No
      │
      ▼
    [END]
```

---

## 🚀 Adding New Workflows

### 1. Create Workflow File
```python
# agents/workflows/my_workflow.py
from typing import TypedDict
from langgraph.graph import StateGraph, END

class MyState(TypedDict):
    input: str
    output: Optional[str]
    current_step: str

class MyWorkflow:
    def __init__(self):
        self.ai_config = get_ai_config()
        self.workflow = self._build_workflow()
    
    def _build_workflow(self) -> StateGraph:
        workflow = StateGraph(MyState)
        workflow.add_node("step1", self.step1_node)
        workflow.add_node("step2", self.step2_node)
        workflow.set_entry_point("step1")
        workflow.add_edge("step1", "step2")
        workflow.add_edge("step2", END)
        return workflow.compile()
    
    def step1_node(self, state: MyState) -> MyState:
        # Process step 1
        state["current_step"] = "step1"
        return state
    
    def step2_node(self, state: MyState) -> MyState:
        # Process step 2
        state["current_step"] = "step2"
        return state
    
    async def execute(self, input_data: str) -> MyState:
        initial_state = {"input": input_data, "output": None, "current_step": "init"}
        return await self.workflow.ainvoke(initial_state)
```

### 2. Register in FastAPI
```python
# main.py
@app.post("/api/v1/my-workflow")
async def my_workflow_endpoint(request: MyRequest):
    from agents.workflows.my_workflow import MyWorkflow
    workflow = MyWorkflow()
    result = await workflow.execute(request.data)
    return {"result": result}
```

---

## 🎯 Best Practices

### 1. State Design
- Keep state flat and simple
- Use Optional for fields that may not be set
- Include error tracking fields
- Add current_step for debugging

### 2. Node Design
- Each node should do ONE thing
- Always return modified state
- Log entry and exit
- Handle exceptions gracefully

### 3. LLM Selection
- **Simple/Fast**: Ollama local
- **Complex**: Groq cloud
- **Privacy-critical**: Always Ollama
- **Embeddings**: NVIDIA NIM (free) or Ollama

### 4. Error Handling
```python
def my_node(state: MyState) -> MyState:
    try:
        # Process
        state["result"] = process()
    except Exception as e:
        logger.error("node_error", error=str(e))
        state["errors"].append(str(e))
    return state
```

### 5. Conditional Routing
- Keep routing logic simple
- Log routing decisions
- Provide clear path names

---

## 📈 Performance Optimization

### LLM Response Time
- Use Ollama for <2s responses
- Use Groq for <1s responses (cloud)
- Cache frequent queries in Redis

### Vector Search
- Limit `k` to 3-5 results
- Use metadata filtering
- Pre-filter by document type

### Workflow Optimization
- Run independent nodes in parallel (future enhancement)
- Cache intermediate results
- Skip unnecessary nodes with conditional routing

---

## 🔍 Debugging

### Enable Workflow Tracing
```python
import langsmith

# Set environment variable
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = "your-key"  # Optional
```

### Check State at Each Step
```python
async def debug_workflow(workflow, initial_state):
    result = await workflow.ainvoke(initial_state)
    print(f"Final state: {result}")
    return result
```

### View Workflow Graph
```python
from langchain.graphs import visualize_graph

visualize_graph(workflow.workflow)
```

---

## 💰 Cost Analysis

### Per Request Costs

| Operation | Provider | Cost |
|-----------|----------|------|
| Intent Classification | Ollama | **$0** |
| Sentiment Analysis | Ollama | **$0** |
| Document Classification | Ollama | **$0** |
| Information Extraction | Groq (free tier) | **$0** |
| Response Generation | Ollama/Groq | **$0** |
| Embeddings | NVIDIA NIM (free) | **$0** |
| Vector Search | Qdrant (self-hosted) | **$0** |

**Total per workflow execution: $0**

### Scalability
- Ollama: Unlimited requests (local)
- Groq: 14,400 requests/day FREE
- NVIDIA NIM: 1000+ requests/day FREE
- Qdrant: Unlimited (self-hosted)

---

## 🧪 Testing

### Unit Test Nodes
```python
def test_classify_intent_node():
    workflow = create_customer_service_workflow()
    state = {"query": "What's my balance?", "intent": None}
    result = workflow.classify_intent_node(state)
    assert result["intent"] in ["ACCOUNT_INQUIRY", "GENERAL"]
```

### Integration Test Workflow
```python
@pytest.mark.asyncio
async def test_customer_service_workflow():
    workflow = create_customer_service_workflow()
    result = await workflow.handle_query(
        user_id="TEST",
        session_id="TEST-SESSION",
        query="I need help with UPI payment"
    )
    assert result["response"] is not None
    assert result["intent"] == "UPI_ISSUE"
```

---

## 📚 Resources

- [LangGraph Docs](https://python.langchain.com/docs/langgraph)
- [LangChain Docs](https://python.langchain.com/)
- [Ollama Models](https://ollama.com/library)
- [Groq API](https://console.groq.com/)
- [NVIDIA NIM](https://build.nvidia.com/)

---

**Production-ready AI workflows with $0/month operational costs! 🚀**
