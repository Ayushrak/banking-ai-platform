"""
CrewAI Multi-Agent System for Bank Product Comparison
Specialized agents collaborate to analyze and compare banking products
"""
from typing import List, Dict, Any
from crewai import Agent, Task, Crew, Process
from langchain_community.llms import Ollama
from langchain_groq import ChatGroq
import structlog

from config.free_ai_config import get_ai_config

logger = structlog.get_logger()


class BankComparisonCrew:
    """
    Multi-agent crew for comparing banking products across multiple banks
    
    Agents:
    1. Researcher - Gathers information about banking products
    2. Analyst - Analyzes features, rates, and benefits
    3. Calculator - Computes costs, returns, EMI
    4. Report Writer - Creates comprehensive comparison report
    """
    
    def __init__(self, use_groq: bool = False):
        self.ai_config = get_ai_config()
        self.use_groq = use_groq
        self.llm = self._get_llm()
        
        # Create specialized agents
        self.researcher = self._create_researcher()
        self.analyst = self._create_analyst()
        self.calculator = self._create_calculator()
        self.report_writer = self._create_report_writer()
        
        logger.info("bank_comparison_crew_initialized", use_groq=use_groq)
    
    def _get_llm(self):
        """Get LLM for crew agents"""
        if self.use_groq and self.ai_config.settings.groq_api_key:
            return ChatGroq(
                model=self.ai_config.settings.default_groq_model,
                api_key=self.ai_config.settings.groq_api_key,
                temperature=0.7
            )
        else:
            return Ollama(
                model=self.ai_config.settings.default_ollama_llm,
                base_url=self.ai_config.settings.ollama_base_url,
                temperature=0.7
            )
    
    def _create_researcher(self) -> Agent:
        """Create Researcher agent"""
        return Agent(
            role="Banking Products Researcher",
            goal="Gather comprehensive information about banking products from multiple banks",
            backstory="""You are an expert banking researcher with deep knowledge of 
            Indian banking products. You specialize in collecting accurate, up-to-date 
            information about loans, credit cards, deposits, and other banking services. 
            You have access to bank websites, policy documents, and rate sheets.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
    
    def _create_analyst(self) -> Agent:
        """Create Analyst agent"""
        return Agent(
            role="Banking Products Analyst",
            goal="Analyze and compare features, benefits, and terms of banking products",
            backstory="""You are a senior financial analyst specializing in banking products. 
            You excel at identifying key differences, hidden fees, and value propositions. 
            You can spot the best deals and understand complex terms and conditions. 
            You always consider the customer's perspective and financial situation.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
    
    def _create_calculator(self) -> Agent:
        """Create Calculator agent"""
        return Agent(
            role="Financial Calculator",
            goal="Calculate costs, EMIs, returns, and total cost of ownership",
            backstory="""You are a financial mathematics expert. You can calculate 
            EMIs, compound interest, total interest payable, effective interest rates, 
            processing fees, and all hidden costs. You provide accurate numerical 
            comparisons that help customers make informed decisions.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
    
    def _create_report_writer(self) -> Agent:
        """Create Report Writer agent"""
        return Agent(
            role="Banking Report Writer",
            goal="Create clear, comprehensive comparison reports for customers",
            backstory="""You are a skilled writer who specializes in financial products. 
            You can take complex analyses and present them in simple, easy-to-understand 
            language. You structure reports logically, highlight key points, and always 
            provide actionable recommendations.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
    
    async def compare_home_loans(
        self,
        loan_amount: float,
        tenure_years: int,
        applicant_profile: Dict[str, Any]
    ) -> str:
        """
        Compare home loans across multiple banks
        
        Args:
            loan_amount: Loan amount in rupees
            tenure_years: Loan tenure in years
            applicant_profile: Dict with income, credit_score, employment_type, etc.
        """
        logger.info("comparing_home_loans", 
                   amount=loan_amount, 
                   tenure=tenure_years)
        
        # Define tasks for each agent
        research_task = Task(
            description=f"""Research home loan products from major Indian banks (HDFC, ICICI, SBI, Axis, Kotak).
            
            For each bank, gather:
            - Current interest rates (fixed and floating)
            - Processing fees and charges
            - Prepayment charges
            - Eligibility criteria
            - Special offers or subsidies
            - Documentation requirements
            
            Loan amount: ₹{loan_amount:,.0f}
            Tenure: {tenure_years} years
            Applicant profile: {applicant_profile}
            """,
            agent=self.researcher,
            expected_output="Detailed information about home loans from 5 major banks"
        )
        
        analysis_task = Task(
            description="""Analyze the home loan products gathered by the researcher.
            
            Compare:
            - Interest rates (which is truly lowest after considering all factors)
            - Total fees and charges
            - Flexibility (prepayment, top-up loans, etc.)
            - Customer service and digital experience
            - Hidden costs or clauses
            
            Consider the applicant's profile to identify best matches.
            """,
            agent=self.analyst,
            expected_output="Detailed analysis comparing features and identifying pros/cons",
            context=[research_task]
        )
        
        calculation_task = Task(
            description=f"""Calculate exact costs for each home loan option.
            
            For each bank, calculate:
            - Monthly EMI
            - Total interest payable
            - Processing fees
            - Total cost of loan over {tenure_years} years
            - Effective interest rate (including all fees)
            - Savings if prepaying after 5 years
            
            Use standard EMI formula: EMI = P × r × (1 + r)^n / ((1 + r)^n - 1)
            where P = principal, r = monthly rate, n = number of months
            
            Loan amount: ₹{loan_amount:,.0f}
            Tenure: {tenure_years * 12} months
            """,
            agent=self.calculator,
            expected_output="Detailed cost calculations with EMIs and total costs",
            context=[research_task, analysis_task]
        )
        
        report_task = Task(
            description="""Create a comprehensive comparison report for the customer.
            
            Structure:
            1. Executive Summary (top 3 recommendations)
            2. Detailed Comparison Table
            3. Best for Different Needs (lowest EMI, lowest total cost, most flexible)
            4. Important Considerations
            5. Final Recommendation
            
            Make it actionable and easy to understand for a first-time home loan applicant.
            """,
            agent=self.report_writer,
            expected_output="Customer-friendly comparison report with clear recommendations",
            context=[research_task, analysis_task, calculation_task]
        )
        
        # Create and run crew
        crew = Crew(
            agents=[self.researcher, self.analyst, self.calculator, self.report_writer],
            tasks=[research_task, analysis_task, calculation_task, report_task],
            process=Process.sequential,  # Run tasks in sequence
            verbose=True
        )
        
        # Execute
        result = crew.kickoff()
        
        logger.info("home_loan_comparison_complete")
        return str(result)
    
    async def compare_credit_cards(
        self,
        monthly_spend: float,
        spending_categories: List[str],
        user_profile: Dict[str, Any]
    ) -> str:
        """
        Compare credit cards based on spending patterns
        
        Args:
            monthly_spend: Average monthly spending
            spending_categories: e.g., ["groceries", "dining", "fuel", "shopping"]
            user_profile: income, credit_score, etc.
        """
        logger.info("comparing_credit_cards", monthly_spend=monthly_spend)
        
        research_task = Task(
            description=f"""Research credit cards from major banks suitable for the user profile.
            
            Focus on:
            - Reward points/cashback rates
            - Category-specific benefits
            - Annual fees and fee waivers
            - Welcome bonuses
            - Lounge access, fuel surcharge waiver
            - Interest-free period
            
            Monthly spend: ₹{monthly_spend:,.0f}
            Categories: {', '.join(spending_categories)}
            Profile: {user_profile}
            """,
            agent=self.researcher,
            expected_output="Credit card options with detailed features"
        )
        
        analysis_task = Task(
            description="""Analyze credit cards based on spending pattern.
            
            Compare:
            - Reward rates for specific categories
            - Annual cost vs benefits
            - Special features matching user needs
            - Eligibility and approval chances
            """,
            agent=self.analyst,
            expected_output="Analysis of best cards for given spending pattern",
            context=[research_task]
        )
        
        calculation_task = Task(
            description=f"""Calculate annual value for each card.
            
            Calculate:
            - Total rewards earned (based on ₹{monthly_spend:,.0f}/month)
            - Annual fee (after waivers if applicable)
            - Net benefit (rewards - fees)
            - Break-even spending (if fee is charged)
            - Reward rate as % of spend
            """,
            agent=self.calculator,
            expected_output="Financial calculations showing net benefit",
            context=[research_task, analysis_task]
        )
        
        report_task = Task(
            description="""Create credit card comparison report.
            
            Include:
            1. Top 3 recommendations with rationale
            2. Comparison table
            3. Pros and cons of each card
            4. Application tips
            """,
            agent=self.report_writer,
            expected_output="Clear comparison report with recommendations",
            context=[research_task, analysis_task, calculation_task]
        )
        
        crew = Crew(
            agents=[self.researcher, self.analyst, self.calculator, self.report_writer],
            tasks=[research_task, analysis_task, calculation_task, report_task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        logger.info("credit_card_comparison_complete")
        return str(result)
    
    async def analyze_loan_eligibility(
        self,
        loan_type: str,
        loan_amount: float,
        applicant_data: Dict[str, Any]
    ) -> str:
        """
        Analyze loan eligibility across multiple banks
        
        Args:
            loan_type: "home", "personal", "car", "business"
            loan_amount: Requested amount
            applicant_data: income, credit_score, existing_loans, etc.
        """
        logger.info("analyzing_loan_eligibility", 
                   type=loan_type,
                   amount=loan_amount)
        
        research_task = Task(
            description=f"""Research eligibility criteria for {loan_type} loans.
            
            Gather:
            - Minimum income requirements
            - Credit score requirements
            - Age limits
            - Employment type criteria
            - Debt-to-income ratio limits
            - Documentation needed
            
            Loan amount: ₹{loan_amount:,.0f}
            """,
            agent=self.researcher,
            expected_output="Eligibility criteria from multiple banks"
        )
        
        analysis_task = Task(
            description=f"""Analyze applicant's eligibility.
            
            Applicant details: {applicant_data}
            
            For each bank, assess:
            - Likelihood of approval (high/medium/low)
            - Any gaps in eligibility
            - Suggestions to improve chances
            - Expected loan amount (if different from requested)
            """,
            agent=self.analyst,
            expected_output="Eligibility assessment for each bank",
            context=[research_task]
        )
        
        calculation_task = Task(
            description="""Calculate key eligibility metrics.
            
            Calculate:
            - Debt-to-income ratio
            - Loan-to-value ratio (if applicable)
            - Maximum eligible loan amount
            - Affordable EMI based on income
            """,
            agent=self.calculator,
            expected_output="Financial eligibility calculations",
            context=[research_task, analysis_task]
        )
        
        report_task = Task(
            description="""Create eligibility analysis report.
            
            Include:
            1. Summary (Yes/Maybe/No for each bank)
            2. Banks most likely to approve
            3. Suggestions to improve eligibility
            4. Alternative options if not eligible
            5. Next steps
            """,
            agent=self.report_writer,
            expected_output="Actionable eligibility report",
            context=[research_task, analysis_task, calculation_task]
        )
        
        crew = Crew(
            agents=[self.researcher, self.analyst, self.calculator, self.report_writer],
            tasks=[research_task, analysis_task, calculation_task, report_task],
            process=Process.sequential,
            verbose=True
        )
        
        result = crew.kickoff()
        logger.info("eligibility_analysis_complete")
        return str(result)


# Factory function
def create_bank_comparison_crew(use_groq: bool = False) -> BankComparisonCrew:
    """Create bank comparison crew"""
    return BankComparisonCrew(use_groq=use_groq)
