import streamlit as st
import time
from agent import Agent

# Page Config
st.set_page_config(page_title="Ma-Salamat", page_icon="🤰", layout="wide")

# Load CSS
def local_css(file_name):
    with open(file_name) as f:
        st.markdown(f'<style>{f.read()}</style>', unsafe_allow_html=True)

local_css("style.css")

# Initialize Agent
if "agent" not in st.session_state:
    st.session_state.agent = Agent()

if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar - Patient Dashboard & Thinking Trace
with st.sidebar:
    st.title("🤰 Ma-Salamat")
    st.markdown("### Patient Dashboard")
    
    # Static Patient Data
    st.info("**Patient:** Zainab Bibi")
    st.text("Age: 26 | ID: #ZN-892")
    st.text("Pregnancy Week: 32")
    
    st.markdown("---")
    st.markdown("#### Vitals (Last Check)")
    
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Heart Rate", "88 bpm")
    with col2:
        st.markdown("**BP:** <span class='vital-danger'>140/95</span>", unsafe_allow_html=True)
        st.caption("High Risk!")
        
    st.markdown("---")
    
    st.markdown("### 🧠 Agent Thinking Trace")
    thinking_container = st.empty()


# Main Chat Interface
st.header("Coordinator Agent (Urdu/English)")
st.caption("Ensuring Safe Motherhood in Rural Pakistan")

# Display Chat History
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "emergency_data" in message and message["emergency_data"]:
             with st.status("🚨 Emergency Protocol Activated", expanded=True):
                st.write(message["emergency_data"]["lhw_status"])
                st.write(f"**Directed to:** {message['emergency_data']['hospital']['name']}")
                st.map({"lat": [24.8607], "lon": [67.0011]}) # Simple mock map

# User Input
if prompt := st.chat_input("Apni tabiyat ke baray mein batayein... (Tell me about your health...)"):
    
    # Add User Message to Chat
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Agent Processing
    with st.spinner("Analyzing..."):
        # Update Sidebar "Thinking"
        thinking_container.markdown("Using Tools...")
        
        # Run Agent
        response_data = st.session_state.agent.run(prompt)
        
        # Update Thinking with Steps
        trace_text = ""
        for step in response_data["steps"]:
            trace_text += f"<div class='thinking-box'>{step}</div>"
            # Simulate real-time thinking
            time.sleep(0.3) 
            thinking_container.markdown(trace_text, unsafe_allow_html=True)

    # Add Assistant Message to Chat
    st.session_state.messages.append({
        "role": "assistant", 
        "content": response_data["text"],
        "emergency_data": response_data["emergency_data"]
    })
    
    with st.chat_message("assistant"):
        st.markdown(response_data["text"])
        
        # Display Emergency UI if needed
        if response_data["emergency_data"]:
             with st.status("🚨 Emergency Protocol Activated", expanded=True):
                st.error("Severe Symptoms Detected!")
                st.write(response_data["emergency_data"]["lhw_status"])
                st.write(f"**Nearest Facility:** {response_data['emergency_data']['hospital']['name']}")
                st.write(f"**Distance:** {response_data['emergency_data']['hospital']['distance']}")
