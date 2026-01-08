from typing import List, Optional, Dict
from dataclasses import dataclass, field

@dataclass
class MathProblem:
    original_text: str
    image_path: Optional[str] = None
    audio_path: Optional[str] = None
    parsed_text: Optional[str] = None
    topic: Optional[str] = None
    subtopic: Optional[str] = None
    variables: List[str] = field(default_factory=list)
    constraints: List[str] = field(default_factory=list)
    needs_clarification: bool = False
    clarification_question: Optional[str] = None

@dataclass
class SolutionStep:
    step_number: int
    description: str
    equation: Optional[str] = None
    explanation: str = ""

@dataclass
class FullSolution:
    problem_id: str
    steps: List[SolutionStep]
    final_answer: str
    confidence_score: float
    verifier_feedback: str = ""
    retrieved_context: List[str] = field(default_factory=list)
