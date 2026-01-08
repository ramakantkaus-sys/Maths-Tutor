import re
import json
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from agents.base_agent import BaseAgent
from config import Config
from models import MathProblem

class ParserAgent(BaseAgent):
    def __init__(self):
        super().__init__("Parser Agent")
        self.llm = ChatOpenAI(model=Config.LLM_MODEL, temperature=0.0)
        
        self.prompt = ChatPromptTemplate.from_template(
            """
            You are an expert Math Problem Parser. extract structured information from the user's input.
            
            Input Text: {input_text}
            
            Task:
            1. Clean the text (remove non-math artifacts).
            2. Extract variables, if any.
            3. Identify constraints, if any.
            4. Detect ambiguity. If the problem is unclear or missing information, set 'needs_clarification' to true and provide a question.
            
            Output JSON format:
            {{
                "cleaned_text": "The clear math problem text",
                "variables": ["x", "y"],
                "constraints": ["x > 0"],
                "needs_clarification": boolean,
                "clarification_question": "string or null"
            }}
            """
        )

    def process_text(self, text: str) -> MathProblem:
        """Process raw text and return a MathProblem object."""
        try:
            chain = self.prompt | self.llm
            response = chain.invoke({"input_text": text})
            content = response.content
            
            # Simple cleanup to handle potential markdown code blocks in response
            if "```json" in content:
                content = content.replace("```json", "").replace("```", "")
            
            data = json.loads(content)
            
            return MathProblem(
                original_text=text,
                parsed_text=data.get("cleaned_text", text),
                variables=data.get("variables", []),
                constraints=data.get("constraints", []),
                needs_clarification=data.get("needs_clarification", False),
                clarification_question=data.get("clarification_question")
            )
        except Exception as e:
            print(f"Error in Parser Agent: {e}")
            # Fallback to simple object
            return MathProblem(
                original_text=text,
                parsed_text=text,
                needs_clarification=True,
                clarification_question="Failed to parse structure. Please verify the input."
            )
