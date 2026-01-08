from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from agents.base_agent import BaseAgent
from config import Config
from models import MathProblem, FullSolution
import json

class VerifierAgent(BaseAgent):
    def __init__(self):
        super().__init__("Verifier Agent")
        self.llm = ChatOpenAI(model=Config.LLM_MODEL, temperature=0.0)
        
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are a strict Math Verifier. Review the solution provided for the problem.
            
            Problem: {problem_text}
            
            Proposed Solution Steps:
            {solution_steps}
            
            Proposed Final Answer: {final_answer}
            
            Task:
            1. Check for logical errors in steps.
            2. Check for calculation errors.
            3. Verify units and domain constraints.
            4. Provide a confidence score (0.0 to 1.0).
            
            Output JSON format:
            {{
                "is_correct": boolean,
                "confidence_score": float,
                "feedback": "Detailed feedback on what is correct or incorrect",
                "corrected_answer": "If incorrect, provide the correct answer here, else null"
            }}
            """
        )

    def verify(self, problem: MathProblem, solution: FullSolution) -> FullSolution:
        steps_text = "\n".join([f"{s.step_number}. {s.description} ({s.equation})" for s in solution.steps])
        
        try:
            chain = self.prompt | self.llm
            response = chain.invoke({
                "problem_text": problem.parsed_text,
                "solution_steps": steps_text,
                "final_answer": solution.final_answer
            })
            
            content = response.content.replace("```json", "").replace("```", "").strip()
            data = json.loads(content)
            
            solution.confidence_score = float(data.get("confidence_score", solution.confidence_score))
            solution.verifier_feedback = data.get("feedback", "")
            
            # If verifier is very confident it's wrong, we might want to flag it
            if not data.get("is_correct") and data.get("confidence_score") > 0.8:
                 solution.verifier_feedback = f"VERIFICATION FAILED: {data.get('feedback')}"
                 
        except Exception as e:
            print(f"Error in Verifier Agent: {e}")
            
        return solution
