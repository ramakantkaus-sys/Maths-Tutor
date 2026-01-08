from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from agents.base_agent import BaseAgent
from config import Config
from models import MathProblem

class IntentRouterAgent(BaseAgent):
    def __init__(self):
        super().__init__("Intent Router Agent")
        self.llm = ChatOpenAI(model=Config.LLM_MODEL, temperature=0.0)
        
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are a Math Expert Router. Classify the following math problem into one of the following topics:
            - Algebra
            - Probability
            - Calculus
            - Linear Algebra
            - Other
            
            Also identify the subtopic (e.g., "Quadratic Equations", "Integration", "Bayes Theorem").
            
            Problem: {problem_text}
            
            Output JSON format:
            {{
                "topic": "Topic Name",
                "subtopic": "Subtopic Name"
            }}
            """
        )

    def route(self, problem: MathProblem) -> MathProblem:
        """Update the MathProblem with topic and subtopic."""
        if not problem.parsed_text:
            return problem
            
        try:
            chain = self.prompt | self.llm
            response = chain.invoke({"problem_text": problem.parsed_text})
            
            # Clean response
            content = response.content.replace("```json", "").replace("```", "").strip()
            import json
            data = json.loads(content)
            
            problem.topic = data.get("topic", "Other")
            problem.subtopic = data.get("subtopic", "General")
            
        except Exception as e:
            print(f"Error in Intent Router: {e}")
            problem.topic = "Unclassified"
            
        return problem
