import sys
import os

# Add project root to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def test_imports():
    print("Testing imports...")
    try:
        from config import Config
        from models import MathProblem
        from agents.parser_agent import ParserAgent
        from agents.solver_agent import SolverAgent
        from app import get_resources
        print("Imports successful!")
    except Exception as e:
        print(f"Import Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_imports()
