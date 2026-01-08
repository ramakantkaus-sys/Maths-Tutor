from agents.base_agent import BaseAgent
from models import FullSolution

class ExplainerAgent(BaseAgent):
    def __init__(self):
        super().__init__("Explainer Agent")

    def explain(self, solution: FullSolution) -> str:
        """
        Convert the solution object into a readable markdown explanation.
        Since the Solver already produces structured steps, this agent primarily
        formats them nicely.
        """
        explanation = "## Step-by-Step Solution\n\n"
        
        for step in solution.steps:
            explanation += f"**Step {step.step_number}**\n"
            explanation += f"{step.description}\n"
            if step.equation:
                explanation += f"$$ {step.equation} $$\n"
            explanation += f"_{step.explanation}_\n\n"
            
        explanation += f"### Final Answer\n{solution.final_answer}\n"
        
        if solution.verifier_feedback:
            explanation += f"\n> [!NOTE]\n> **Verifier Feedback**: {solution.verifier_feedback}\n"
            
        if solution.retrieved_context:
            explanation += "\n---\n**Sources/References:**\n"
            for ctx in solution.retrieved_context[:2]: # Show top 2
                explanation += f"- {ctx[:100]}...\n"
                
        return explanation
