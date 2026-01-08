# Math Mentor Agent 🧮

A production-ready, multimodal AI Math Tutor capable of solving JEE-level problems in Algebra, Calculus, Probability, and Linear Algebra.

## 🌟 Features
- **Multimodal Inputs**: Accepts Text, Images (OCR), and Audio (Whisper).
- **Multi-Agent Architecture**: 
  - **Parser**: Cleans and structures input.
  - **Router**: Directs to specific domain logic.
  - **Solver**: Uses RAG (Retrieval Augmented Generation) + LLM to solve problems.
  - **Verifier**: Double-checks the math and logic.
  - **Explainer**: Generates student-friendly, step-by-step explanations.
- **RAG Powered**: Retrieves relevant formulas and similar problems from a knowledge base.
- **Human-in-the-Loop (HITL)**: Allows users to verify/edit inputs and provide feedback.
- **Persistent Memory**: Remembers past interactions to improve context.

## 🏗️ Architecture
```mermaid
graph TD
    User[User Input] --> UI[Streamlit UI]
    UI --> Input{Input Mode}
    Input -->|Text| Parser[Parser Agent]
    Input -->|Image| OCR[OCR Processor] --> Parser
    Input -->|Audio| ASR[Audio Processor] --> Parser
    
    Parser --> HITL1[User Verify Input]
    HITL1 --> Router[Intent Router Agent]
    
    Router --> Solver[Solver Agent]
    
    Solver <--> KB[(Knowledge Base RAG)]
    Solver --> Verifier[Verifier Agent]
    
    Verifier --> Explainer[Explainer Agent]
    Explainer --> UI
    
    UI --> Feedback[User Feedback]
    Feedback --> Memory[(Persistent Memory)]
    Memory --> Solver
```

## 🚀 Setup & Run

### Prerequisites
1. **Python 3.9+**
2. **OpenAI API Key**
3. **Tesseract OCR** (Optional, for local image processing)
   - [Windows Installer](https://github.com/UB-Mannheim/tesseract/wiki)
   - Add to PATH or configure in `config.py`

### Installation
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd "MATHS TUTOR AGENT"
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate   # Windows
   # source venv/bin/activate # Mac/Linux
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Configure Environment:
   Create a `.env` file in the root directory:
   ```
   OPENAI_API_KEY=sk-your-key-here
   ```

### Running the App
```bash
streamlit run app.py
```

## 🧪 Testing
Run the test suite:
```bash
python tests/test_imports.py
```

## 📝 Evaluation Summary
- **Strengths**: Robust multi-agent chain, proper ambiguity handling, and clear explanation generation.
- **Limitations**: OCR accuracy depends on Tesseract installation; local audio processing requires ffmpeg (handled via OpenAI API for reliability).
- **Future Improvments**: Add a symbolic math solver (SymPy) tool for 100% precision in calculation.

---
Built by Antigravity
