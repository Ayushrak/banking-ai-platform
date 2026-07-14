# CrewAI Multi-Agent Systems for Banking

## Overview

Production-ready **multi-agent collaboration** using CrewAI with the **100% FREE stack**. Specialized agents work together on complex banking tasks like product comparison and loan analysis.

---

## 🤖 Agent Roles

### 1. Researcher Agent
**Role**: Gathers information about banking products  
**Expertise**: Bank rates, policies, features, documentation requirements  
**Output**: Comprehensive data collection from multiple sources

### 2. Analyst Agent
**Role**: Analyzes and compares banking products  
**Expertise**: Feature comparison, hidden costs, value propositions  
**Output**: Detailed analysis with pros/cons

### 3. Calculator Agent  
**Role**: Performs financial calculations  
**Expertise**: EMI calculation, interest computation, cost analysis  
**Output**: Accurate numerical comparisons

### 4. Report Writer Agent
**Role**: Creates customer-friendly reports  
**Expertise**: Clear communication, structured reporting, recommendations  
**Output**: Actionable comparison reports

---

## 🔄 Crew Workflows

### Home Loan Comparison Crew

**Task Flow**:
```
Researcher → Analyst → Calculator → Report Writer
```

**Process**:
1. **Research**: Gather loan products from 5+ banks
2. **Analysis**: Compare features, terms, flexibility
3. **Calculate**: Compute EMIs, total costs, savings
4. **Report**: Create comprehensive comparison with recommendations

**Example**:
```python
from agents.crews.bank_comparison_crew import create_bank_comparison_crew

crew = create_bank_comparison_crew(use_groq=False)  # Use local Ollama

result = await crew.compare_home_loans(
    loan_amount=5000000,  # ₹50 lakhs
    tenure_years=20,
    applicant_profile={
        "monthly_income": 150000,
        "credit_score": 750,
        "employment_type": "salaried",
        "age": 35
    }
)

print(result)
```

**Output**:
```
EXECUTIVE SUMMARY
==================
Top 3 Home Loan Recommendations:

1. HDFC Bank - Lowest Total Cost
   - Interest Rate: 8.50% p.a.
   - EMI: ₹43,391
   - Total Interest: ₹54,13,840
   - Best For: Lowest overall cost

2. SBI Bank - Lowest EMI
   - Interest Rate: 8.45% p.a.
   - EMI: ₹43,100
   - Total Interest: ₹53,44,000
   - Best For: Lower monthly burden

3. ICICI Bank - Most Flexible
   - Interest Rate: 8.65% p.a.
   - EMI: ₹43,850
   - Zero prepayment charges
   - Best For: Flexibility to prepay

DETAILED COMPARISON
===================
[Full comparison table with all 5 banks]

RECOMMENDATION
==============
Based on your profile (income: ₹1.5L, credit score: 750), 
we recommend SBI Bank for the lowest EMI...
```

---

### Credit Card Comparison Crew

**Task Flow**:
```
Researcher → Analyst → Calculator → Report Writer
```

**Example**:
```python
crew = create_bank_comparison_crew()

result = await crew.compare_credit_cards(
    monthly_spend=50000,
    spending_categories=["dining", "shopping", "groceries", "fuel"],
    user_profile={
        "annual_income": 1200000,
        "credit_score": 780,
        "age": 30
    }
)
```

**Output**:
```
TOP 3 CREDIT CARD RECOMMENDATIONS
==================================

1. HDFC Diners Club Black - Best Overall Value
   - Annual Fee: ₹10,000 (waived on ₹5L spend)
   - Reward Rate: 3.3% average
   - Annual Benefit: ₹19,800
   - Net Gain: ₹9,800

2. ICICI Amazon Pay - Best for Online Shopping
   - Annual Fee: ₹0
   - Cashback: 5% on Amazon, 1% elsewhere
   - Annual Benefit: ₹12,000
   - Best For: Heavy Amazon users

3. SBI Card Elite - Best for Dining
   - Annual Fee: ₹4,999
   - 10X rewards on dining & groceries
   - Annual Benefit: ₹15,600
   - Net Gain: ₹10,601
```

---

### Loan Eligibility Analysis Crew

**Task Flow**:
```
Researcher → Analyst → Calculator → Report Writer
```

**Example**:
```python
result = await crew.analyze_loan_eligibility(
    loan_type="home",
    loan_amount=8000000,  # ₹80 lakhs
    applicant_data={
        "monthly_income": 120000,
        "credit_score": 680,
        "existing_loans": [
            {"type": "car_loan", "emi": 15000}
        ],
        "employment_type": "salaried",
        "age": 40,
        "job_tenure_years": 3
    }
)
```

**Output**:
```
ELIGIBILITY ASSESSMENT
======================

HIGH PROBABILITY (70-90% approval chance):
------------------------------------------
✅ SBI Bank
   - Eligible amount: ₹75 lakhs (93% of requested)
   - Reason: Good debt-to-income ratio
   
✅ HDFC Bank  
   - Eligible amount: ₹70 lakhs (87% of requested)
   - Reason: Meets income criteria

MEDIUM PROBABILITY (40-70% approval chance):
--------------------------------------------
⚠️ ICICI Bank
   - Eligible amount: ₹80 lakhs
   - Issue: Credit score slightly low (need 700+)
   - Suggestion: Improve score or get co-applicant

LOW PROBABILITY (<40% approval chance):
---------------------------------------
❌ Kotak Bank
   - Issue: Debt-to-income ratio at limit with existing car loan
   
RECOMMENDATIONS TO IMPROVE:
---------------------------
1. Increase credit score from 680 to 720+ (6-12 months)
2. Consider co-applicant to boost eligibility
3. Close car loan or reduce EMI burden
4. Apply to SBI first (highest approval chance)
```

---

## 🎯 Key Features

### Sequential Processing
Agents work in sequence, each building on previous agent's output:
- Ensures logical flow of information
- Each agent specializes in their domain
- Final output is comprehensive and well-structured

### Context Sharing
Agents share context through task dependencies:
```python
analysis_task = Task(
    description="...",
    agent=analyst,
    context=[research_task]  # Has access to research output
)
```

### FREE LLM Selection
```python
# Local (Ollama) - FREE, unlimited, privacy-first
crew = create_bank_comparison_crew(use_groq=False)

# Cloud (Groq) - FREE tier, faster for complex tasks
crew = create_bank_comparison_crew(use_groq=True)
```

---

## 📊 Comparison: Crew vs Single Agent

| Aspect | Single Agent | CrewAI Multi-Agent |
|--------|--------------|-------------------|
| **Task Complexity** | Simple queries | Complex analysis |
| **Specialization** | Generalist | 4 specialists |
| **Output Quality** | Good | Excellent |
| **Depth** | Surface level | Comprehensive |
| **Structure** | Basic | Well-organized |
| **Reliability** | Moderate | High |
| **Use Case** | Quick answers | Detailed reports |

---

## 🔧 Advanced Configuration

### Custom Agents

```python
# Create custom agent
custom_agent = Agent(
    role="Loan Documentation Expert",
    goal="Guide customers through loan documentation",
    backstory="""Expert in banking documentation...""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

# Create custom task
doc_task = Task(
    description="List all documents needed for home loan",
    agent=custom_agent,
    expected_output="Checklist of documents"
)
```

### Parallel Processing (Advanced)

```python
# Research multiple products in parallel
crew = Crew(
    agents=[agent1, agent2, agent3],
    tasks=[task1, task2, task3],
    process=Process.parallel  # Run tasks in parallel
)
```

### Agent Delegation

```python
# Manager can delegate to workers
manager = Agent(
    role="Banking Manager",
    goal="Coordinate analysis",
    allow_delegation=True,  # Can delegate to other agents
    llm=llm
)
```

---

## 💰 Cost Analysis

### Traditional Approach
Single powerful LLM (GPT-4) for entire analysis:
- **Cost per analysis**: ~$2-5
- **Monthly cost (1000 analyses)**: ~$2,000-5,000

### Our Multi-Agent Approach
4 specialized agents with FREE LLMs:
- **Cost per analysis**: **$0**
- **Monthly cost**: **$0**
- **Quality**: Comparable or better (specialization advantage)

**Annual Savings**: ~$24,000 - $60,000

---

## 🧪 Testing

### Test Crew Execution

```python
import pytest

@pytest.mark.asyncio
async def test_home_loan_comparison():
    crew = create_bank_comparison_crew(use_groq=False)
    
    result = await crew.compare_home_loans(
        loan_amount=3000000,
        tenure_years=15,
        applicant_profile={"income": 100000, "credit_score": 750}
    )
    
    assert "HDFC" in result or "ICICI" in result or "SBI" in result
    assert "EMI" in result
    assert "recommendation" in result.lower()
```

### Test Individual Agents

```python
def test_researcher_agent():
    crew = BankComparisonCrew()
    agent = crew.researcher
    
    assert agent.role == "Banking Products Researcher"
    assert agent.llm is not None
```

---

## 🎓 Best Practices

### 1. Clear Task Descriptions
```python
# ❌ Vague
description="Compare loans"

# ✅ Specific
description="""Compare home loans from HDFC, ICICI, SBI.
For each bank analyze:
- Interest rates (fixed vs floating)
- Processing fees
- Prepayment charges
Include specific numbers and percentages."""
```

### 2. Proper Context Chaining
```python
# Research first
research_task = Task(...)

# Analysis uses research context
analysis_task = Task(
    ...,
    context=[research_task]  # Can access research output
)
```

### 3. Expected Output Clarity
```python
# ❌ Unclear
expected_output="Some analysis"

# ✅ Clear
expected_output="Comparison table with 5 banks showing rates, fees, and EMIs"
```

### 4. LLM Selection
```python
# Simple comparison: Use Ollama (fast, local)
crew = create_bank_comparison_crew(use_groq=False)

# Complex multi-product analysis: Use Groq (powerful, fast)
crew = create_bank_comparison_crew(use_groq=True)
```

---

## 🚀 Integration with Main API

### Option 1: Import in existing endpoint

```python
# In main.py or bank_service.py
from agents.crews.bank_comparison_crew import create_bank_comparison_crew

@app.post("/api/v1/compare/home-loans")
async def compare_home_loans(request: LoanComparisonRequest):
    crew = create_bank_comparison_crew(use_groq=False)
    
    result = await crew.compare_home_loans(
        loan_amount=request.amount,
        tenure_years=request.tenure,
        applicant_profile=request.profile
    )
    
    return {"report": result}
```

### Option 2: Standalone crew service

```bash
# Run crew service separately
python crew_service.py

# Access at http://localhost:8002
```

---

## 🔮 Future Enhancements

- [ ] Add Investment Advisor crew
- [ ] Add Tax Planning crew
- [ ] Add Insurance Comparison crew
- [ ] Add Credit Score Improvement crew
- [ ] Enable agent memory/learning
- [ ] Add tool usage (web scraping, APIs)
- [ ] Real-time bank rate fetching
- [ ] A/B testing different agent configurations

---

## 📚 Resources

- [CrewAI Documentation](https://docs.crewai.com/)
- [CrewAI GitHub](https://github.com/joaomdmoura/crewAI)
- [LangChain Agents](https://python.langchain.com/docs/modules/agents/)

---

**Production-ready multi-agent collaboration with $0/month cost! 🚀**
