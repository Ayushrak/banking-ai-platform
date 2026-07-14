"""
Standalone CrewAI Multi-Agent Service
Can be run independently for complex banking analysis tasks
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import structlog
import uvicorn

from agents.crews.bank_comparison_crew import create_bank_comparison_crew

logger = structlog.get_logger()

# Create FastAPI app
app = FastAPI(
    title="Banking CrewAI Service",
    description="Multi-agent collaboration for banking analysis (100% FREE stack)",
    version="1.0.0"
)


# ============================================
# REQUEST/RESPONSE MODELS
# ============================================

class HomeLoanComparisonRequest(BaseModel):
    loan_amount: float
    tenure_years: int
    applicant_profile: Dict[str, Any]
    use_groq: bool = False


class CreditCardComparisonRequest(BaseModel):
    monthly_spend: float
    spending_categories: List[str]
    user_profile: Dict[str, Any]
    use_groq: bool = False


class LoanEligibilityRequest(BaseModel):
    loan_type: str  # "home", "personal", "car", "business"
    loan_amount: float
    applicant_data: Dict[str, Any]
    use_groq: bool = False


class CrewResponse(BaseModel):
    report: str
    agents_involved: List[str]
    llm_used: str
    cost: str = "$0"


# ============================================
# CREW ENDPOINTS
# ============================================

@app.get("/")
async def root():
    return {
        "service": "Banking CrewAI Service",
        "agents": [
            "Researcher - Gathers banking product information",
            "Analyst - Analyzes and compares products",
            "Calculator - Performs financial calculations",
            "Report Writer - Creates comprehensive reports"
        ],
        "stack": {
            "llm_local": "Ollama (FREE)",
            "llm_cloud": "Groq (FREE tier)"
        },
        "cost": "$0/month",
        "docs": "/docs"
    }


@app.get("/health")
async def health():
    """Health check"""
    return {
        "status": "healthy",
        "service": "crewai-multi-agent",
        "agents": 4
    }


@app.post("/compare/home-loans", response_model=CrewResponse)
async def compare_home_loans(request: HomeLoanComparisonRequest):
    """
    Compare home loans using multi-agent crew
    
    Agents collaborate to:
    1. Research loan products from multiple banks
    2. Analyze features and terms
    3. Calculate EMIs and total costs
    4. Create comprehensive comparison report
    """
    try:
        logger.info("home_loan_comparison_request",
                   amount=request.loan_amount,
                   tenure=request.tenure_years)
        
        # Create crew
        crew = create_bank_comparison_crew(use_groq=request.use_groq)
        
        # Execute comparison
        report = await crew.compare_home_loans(
            loan_amount=request.loan_amount,
            tenure_years=request.tenure_years,
            applicant_profile=request.applicant_profile
        )
        
        llm_used = crew.ai_config.settings.default_groq_model if request.use_groq else crew.ai_config.settings.default_ollama_llm
        
        response = CrewResponse(
            report=report,
            agents_involved=["Researcher", "Analyst", "Calculator", "Report Writer"],
            llm_used=llm_used,
            cost="$0"
        )
        
        logger.info("home_loan_comparison_complete")
        return response
        
    except Exception as e:
        logger.error("home_loan_comparison_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")


@app.post("/compare/credit-cards", response_model=CrewResponse)
async def compare_credit_cards(request: CreditCardComparisonRequest):
    """
    Compare credit cards using multi-agent crew
    
    Analyzes best cards based on spending patterns and calculates annual value
    """
    try:
        logger.info("credit_card_comparison_request",
                   monthly_spend=request.monthly_spend)
        
        crew = create_bank_comparison_crew(use_groq=request.use_groq)
        
        report = await crew.compare_credit_cards(
            monthly_spend=request.monthly_spend,
            spending_categories=request.spending_categories,
            user_profile=request.user_profile
        )
        
        llm_used = crew.ai_config.settings.default_groq_model if request.use_groq else crew.ai_config.settings.default_ollama_llm
        
        response = CrewResponse(
            report=report,
            agents_involved=["Researcher", "Analyst", "Calculator", "Report Writer"],
            llm_used=llm_used
        )
        
        logger.info("credit_card_comparison_complete")
        return response
        
    except Exception as e:
        logger.error("credit_card_comparison_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Comparison failed: {str(e)}")


@app.post("/analyze/loan-eligibility", response_model=CrewResponse)
async def analyze_loan_eligibility(request: LoanEligibilityRequest):
    """
    Analyze loan eligibility across multiple banks
    
    Provides approval probability and recommendations for each bank
    """
    try:
        logger.info("loan_eligibility_analysis_request",
                   type=request.loan_type,
                   amount=request.loan_amount)
        
        crew = create_bank_comparison_crew(use_groq=request.use_groq)
        
        report = await crew.analyze_loan_eligibility(
            loan_type=request.loan_type,
            loan_amount=request.loan_amount,
            applicant_data=request.applicant_data
        )
        
        llm_used = crew.ai_config.settings.default_groq_model if request.use_groq else crew.ai_config.settings.default_ollama_llm
        
        response = CrewResponse(
            report=report,
            agents_involved=["Researcher", "Analyst", "Calculator", "Report Writer"],
            llm_used=llm_used
        )
        
        logger.info("loan_eligibility_analysis_complete")
        return response
        
    except Exception as e:
        logger.error("loan_eligibility_analysis_error", error=str(e))
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# ============================================
# STARTUP/SHUTDOWN
# ============================================

@app.on_event("startup")
async def startup_event():
    logger.info("crew_service_starting")
    logger.info("multi_agent_system_ready",
               agents=["Researcher", "Analyst", "Calculator", "Report Writer"])


@app.on_event("shutdown")
async def shutdown_event():
    logger.info("crew_service_shutting_down")


# ============================================
# RUN STANDALONE
# ============================================

if __name__ == "__main__":
    uvicorn.run(
        "crew_service:app",
        host="0.0.0.0",
        port=8002,
        reload=True,
        log_level="info"
    )
