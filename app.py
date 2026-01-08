import streamlit as st
import os
import shutil
from PIL import Image
from config import Config
from models import MathProblem, FullSolution
from rag.knowledge_base import KnowledgeBase
from agents.parser_agent import ParserAgent
from agents.intent_router_agent import IntentRouterAgent
from agents.solver_agent import SolverAgent
from agents.verifier_agent import VerifierAgent
from agents.explainer_agent import ExplainerAgent
from utils.ocr_processor import extract_text_from_image
from utils.audio_processor import transcribe_audio
from utils.memory import MemoryManager

# Page Config
st.set_page_config(page_title="Math Mentor AI", layout="wide", page_icon="🧮")

# Initialize Agents & Resources (Cached)
@st.cache_resource
def get_resources():
    kb = KnowledgeBase()
    #kb.ingest_documents() # Uncomment to run once, or run separately.
    memory = MemoryManager()
    parser = ParserAgent()
    router = IntentRouterAgent()
    solver = SolverAgent(kb)
    verifier = VerifierAgent()
    explainer = ExplainerAgent()
    return kb, memory, parser, router, solver, verifier, explainer

kb, memory, parser, router, solver, verifier, explainer = get_resources()

# Session State
if 'current_problem' not in st.session_state:
    st.session_state.current_problem = None
if 'current_solution' not in st.session_state:
    st.session_state.current_solution = None
if 'processing_stage' not in st.session_state:
    st.session_state.processing_stage = "input" # input, verify_input, solving, review

def reset_state():
    st.session_state.current_problem = None
    st.session_state.current_solution = None
    st.session_state.processing_stage = "input"

# Sidebar
st.sidebar.title("Math Mentor 🧠")
mode = st.sidebar.radio("Input Mode", ["Text", "Image", "Audio"])

if st.sidebar.button("Reset / New Problem"):
    reset_state()
    st.rerun()

# --- Main Logic ---

st.title("🧮 Multimodal Math Mentor")
st.markdown("Your AI-powered JEE math tutor. Upload a problem or type it in.")

# 1. INPUT STAGE
if st.session_state.processing_stage == "input":
    
    input_text = ""
    
    if mode == "Text":
        input_text = st.text_area("Enter your math problem here:", height=150)
        if st.button("Analyze"):
            if input_text.strip():
                # Process
                with st.spinner("Parsing..."):
                    prob = parser.process_text(input_text)
                    st.session_state.current_problem = prob
                    st.session_state.processing_stage = "verify_input"
                    st.rerun()
            else:
                st.warning("Please enter some text.")

    elif mode == "Image":
        uploaded_file = st.file_uploader("Upload an image (JPG/PNG)", type=["jpg", "png", "jpeg"])
        if uploaded_file:
            st.image(uploaded_file, caption="Uploaded Image", use_container_width=True)
            if st.button("Extract Text"):
                with st.spinner("Running OCR..."):
                    # Save temp file
                    temp_path = os.path.join(Config.DATA_DIR, "temp_img.jpg")
                    try:
                        os.makedirs(Config.DATA_DIR, exist_ok=True)
                        with open(temp_path, "wb") as f:
                            f.write(uploaded_file.getbuffer())
                        
                        extracted_text = extract_text_from_image(temp_path)
                        prob = parser.process_text(extracted_text)
                        prob.image_path = temp_path
                        st.session_state.current_problem = prob
                        st.session_state.processing_stage = "verify_input"
                        st.rerun()
                    except Exception as e:
                        st.error(f"Error processing image: {e}")

    elif mode == "Audio":
        st.write("### 🎙️ Audio Input")
        st.write("Upload an audio file OR record your voice.")
        
        # Audio Input (Microphone)
        audio_value = st.audio_input("Record voice note")
        
        # File Uploader
        uploaded_audio = st.file_uploader("Or upload audio (WAV/MP3)", type=["wav", "mp3", "m4a"])
        
        # Determine which source to use
        audio_source = audio_value if audio_value else uploaded_audio
        
        if audio_source:
            if uploaded_audio:
                st.audio(audio_source)
            
            if st.button("Transcribe & Solve"):
                with st.spinner("Processing Audio..."):
                    # Save to temp path
                    file_ext = "wav" # Default for st.audio_input
                    if hasattr(audio_source, 'name') and audio_source.name:
                        file_ext = audio_source.name.split('.')[-1]
                        
                    temp_path = os.path.join(Config.DATA_DIR, f"temp_audio.{file_ext}")
                    
                    try:
                        os.makedirs(Config.DATA_DIR, exist_ok=True)
                        with open(temp_path, "wb") as f:
                            f.write(audio_source.getbuffer())
                        
                        # Transcribe
                        transcribed_text = transcribe_audio(temp_path)
                        
                        if "Error" in transcribed_text:
                            st.error(transcribed_text)
                        else:
                            # Process as text
                            prob = parser.process_text(transcribed_text)
                            prob.audio_path = temp_path
                            st.session_state.current_problem = prob
                            st.session_state.processing_stage = "verify_input"
                            st.rerun()
                            
                    except Exception as e:
                        st.error(f"Error processing audio: {e}")

# 2. VERIFY INPUT STAGE (HITL)
elif st.session_state.processing_stage == "verify_input":
    st.subheader("🧐 Verify Input")
    prob: MathProblem = st.session_state.current_problem
    
    col1, col2 = st.columns(2)
    with col1:
        st.info("Input Source")
        st.write(prob.original_text)
        if prob.image_path:
            st.image(prob.image_path, width=200)
    
    with col2:
        st.success("Parsed Structure")
        new_text = st.text_area("Edit Problem Text if needed:", value=prob.parsed_text, height=150)
        
        if prob.needs_clarification:
            st.warning(f"⚠️ Ambiguity Detected: {prob.clarification_question}")
            st.write("Please clarify the problem above.")
        
        if st.button("Confirm & Solve"):
            # Update problem with edits
            prob.parsed_text = new_text
            
            # Route
            with st.spinner("Routing..."):
                prob = router.route(prob)
                st.session_state.current_problem = prob
                st.session_state.processing_stage = "solving"
                st.rerun()

# 3. SOLVING STAGE
elif st.session_state.processing_stage == "solving":
    st.subheader("⚙️ Solving...")
    prob = st.session_state.current_problem
    
    st.write(f"**Topic Detected:** {prob.topic} / {prob.subtopic}")
    
    # Check memory for identical problem
    cached = memory.find_similar(prob.parsed_text)
    if cached:
        st.info("💡 Found similar problem in memory!")
        with st.expander("Show Memory Hit"):
             st.json(cached)
    
    # Agent Trace
    with st.expander("Agent Execution Trace", expanded=False):
        st.write("1. **Intent Router**: Classifying problem...")
        st.write("2. **Knowledge Base**: Retrieving context...")
        st.write("3. **Solver Agent**: Generating steps...")
        
    with st.spinner("Solver Agent working..."):
        solution = solver.solve(prob)
    
    with st.spinner("Verifier Agent checking..."):
        solution = verifier.verify(prob, solution)
        
    st.session_state.current_solution = solution
    st.session_state.processing_stage = "result"
    st.rerun()

# 4. RESULT STAGE
elif st.session_state.processing_stage == "result":
    st.subheader("✅ Solution")
    
    solution = st.session_state.current_solution
    explanation = explainer.explain(solution)
    
    st.markdown(explanation)
    
    st.divider()
    
    # Confidence & Feedback
    col1, col2 = st.columns([1, 2])
    with col1:
        metric_color = "normal"
        if solution.confidence_score > 0.8: metric_color = "normal" 
        elif solution.confidence_score < 0.5: metric_color = "inverse"
        
        st.metric("AI Confidence", f"{solution.confidence_score*100:.1f}%")
        
    with col2:
        st.write("**Was this helpful?**")
        c1, c2, c3 = st.columns([1,1,3])
        if c1.button("👍 Yes"):
            memory.add_interaction(st.session_state.current_problem.parsed_text, solution, "Positive")
            st.success("Thanks! Saved to memory.")
        if c2.button("👎 No"):
             st.session_state.processing_stage = "feedback"
             st.rerun()

elif st.session_state.processing_stage == "feedback":
    st.subheader("Feedback")
    fb = st.text_area("Please explain what was wrong:")
    if st.button("Submit Feedback"):
        memory.add_interaction(st.session_state.current_problem.parsed_text, st.session_state.current_solution, f"Negative: {fb}")
        st.success("Feedback recorded. We will improve!")
        if st.button("Start Over"):
            reset_state()
            st.rerun()
