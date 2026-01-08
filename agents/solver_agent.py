from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from agents.base_agent import BaseAgent
from config import Config
from models import MathProblem, FullSolution, SolutionStep
from rag.knowledge_base import KnowledgeBase
import json

class SolverAgent(BaseAgent):
    def __init__(self, knowledge_base: KnowledgeBase):
        super().__init__("Solver Agent")
        self.llm = ChatOpenAI(model=Config.LLM_MODEL, temperature=0.1)
        self.knowledge_base = knowledge_base
        
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are an expert Math Solver. Solve the given problem step-by-step.
            
            Problem: {problem_text}
            Topic: {topic}
            Constraints: {constraints}
            
            Reference Context (formulas/similar problems):
            {context}
            
            Guidelines:
            1. Use the provided context IF relevant. If context matches, follow the method.
            2. If no context is relevant, solve using standard mathematical principles.
            3. Do NOT hallucinate formulas. If unsure, state that.
            4. Break down the solution into clear, numbered steps.
            5. Provide a final answer.
            
            Output JSON format:
            {{
                "steps": [
                    {{
                        "step_number": 1,
                        "description": "Description of step",
                        "equation": "Equation used/derived",
                        "explanation": "Why this step was taken"
                    }}
                ],
                "final_answer": " The final result",
                "confidence_score": 0.0 to 1.0
            }}
            """
        )

    def solve(self, problem: MathProblem) -> FullSolution:
        # 1. Retrieve context
        context_docs = self.knowledge_base.retrieve(problem.parsed_text)
        context_text = "\n\n".join([doc.page_content for doc in context_docs])
        
        # 2. Generate Solution
        try:
            chain = self.prompt | self.llm
            response = chain.invoke({
                "problem_text": problem.parsed_text,
                "topic": problem.topic,
                "constraints": problem.constraints,
                "context": context_text if context_text else "No specific context retrieved."
            })
            
            content = response.content.replace("```json", "").replace("```", "").strip()
            data = json.loads(content)
            
            steps = [SolutionStep(**step) for step in data.get("steps", [])]
            
            return FullSolution(
                problem_id="generated_id", # Placeholder
                steps=steps,
                final_answer=data.get("final_answer", ""),
                confidence_score=data.get("confidence_score", 0.5),
                retrieved_context=[doc.page_content for doc in context_docs]
            )
            
        except Exception as e:
            print(f"Error in Solver Agent: {e}")
            return FullSolution(
                problem_id="error",
                steps=[],
                final_answer="Error solving problem.",
                confidence_score=0.0
            )
