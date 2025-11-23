"""
NeoStats Retail Competitor Scout - Main Streamlit Application
A production-grade RAG + Web Search application for retail price intelligence.
"""

import streamlit as st
import os
import sys
from pathlib import Path
import tempfile

# Add current directory to path for imports
sys.path.append(str(Path(__file__).parent))

from config.config import OPENROUTER_API_KEY, validate_api_key
from config.prompts import CONCISE_PROMPT, DETAILED_PROMPT, AGENT_SYSTEM_PREFIX
from models.llm import get_llm
from utils.document_loader import get_retriever
from utils.search_tool import get_search_tool
from langchain.agents import AgentType, initialize_agent
from langchain.tools.retriever import create_retriever_tool
from langchain.memory import ConversationBufferMemory

# Page configuration
st.set_page_config(
    page_title="NeoStats Retail Competitor Scout",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
def load_css():
    with open("assets/style.css") as f:
        st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

load_css()

# Header with Settings
col_header, col_settings = st.columns([6, 1])
with col_header:
    st.markdown('<div class="main-header">NeoStats Retail Scout</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub-header">AI-Powered Price Intelligence • Market Analysis • Competitor Tracking</div>', unsafe_allow_html=True)

with col_settings:
    with st.popover("⚙️ Settings"):
        st.subheader("Configuration")
        
        # File uploader
        uploaded_file = st.file_uploader(
            "Product Catalog",
            type=['pdf'],
            help="Upload a PDF containing your product catalog with prices"
        )
        
        # Response mode selector
        response_mode = st.radio(
            "Response Mode",
            options=["Concise", "Detailed"],
            help="Concise: 2-sentence summary | Detailed: Full analysis with sources"
        )
        
        st.divider()
        
        # API Key status
        if OPENROUTER_API_KEY:
            st.success("✅ API Key Loaded")
        else:
            st.error("❌ API Key Missing")
        
        # Generate test data button
        if st.button("🔧 Generate Test Catalog"):
            with st.spinner("Generating..."):
                try:
                    import subprocess
                    result = subprocess.run(
                        [sys.executable, "scripts/generate_mock_data.py"],
                        cwd=Path(__file__).parent,
                        capture_output=True,
                        text=True
                    )
                    if result.returncode == 0:
                        st.success("✅ Generated!")
                    else:
                        st.error(f"Error: {result.stderr}")
                except Exception as e:
                    st.error(f"Error: {str(e)}")

# Dashboard Summary Cards (Mock Data)
col1, col2, col3 = st.columns(3)
with col1:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">150+</div>
        <div class="stat-label">Catalog Items</div>
    </div>
    """, unsafe_allow_html=True)
with col2:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">24</div>
        <div class="stat-label">Market Queries</div>
    </div>
    """, unsafe_allow_html=True)
with col3:
    st.markdown("""
    <div class="stat-card">
        <div class="stat-value">3</div>
        <div class="stat-label">Competitor Alerts</div>
    </div>
    """, unsafe_allow_html=True)

st.divider()

# Footer with How to Use
@st.dialog("How to Use NeoStats")
def show_help():
    st.markdown("""
    ### 🚀 Getting Started
    
    1. **Upload Catalog**: Click the ⚙️ **Settings** button at the top right and upload your product PDF.
    2. **Choose Mode**: Select **Concise** for quick answers or **Detailed** for full reports.
    3. **Ask Questions**: Use the chat bar below to query your data.
    
    ### 💡 Example Queries
    - *"What is the price of Sony WH-1000XM5?"*
    - *"Is our Logitech mouse price competitive?"*
    - *"Compare Samsung SSD pricing"*
    
    The agent searches your catalog and the live web to give you real-time competitive analysis.
    """)

# Inject Footer HTML (Fixed position handled by CSS, button triggers dialog)
st.markdown("""
<div class="footer">
    <span class="footer-text">NeoStats Retail Intelligence Agent © 2024</span>
</div>
""", unsafe_allow_html=True)

# Floating Action Button for Help (using columns to position at bottom right or center)
# Since we can't easily put a button in a fixed footer div with Streamlit, 
# we'll use a sidebar-like trick or just place it at the bottom of the main flow.
# However, the user asked for a footer button. 
# We will place a button at the very bottom of the page content which will visually sit above the fixed footer text.
if st.button("📖 How to Use", use_container_width=True):
    show_help()


# Main content area
def main():
    """Main application logic."""
    
    # Check API key
    if not OPENROUTER_API_KEY:
        st.warning("⚠️ Please set your OpenRouter API key in a `.env` file to continue.")
        st.code("OPENROUTER_API_KEY=your_api_key_here", language="bash")
        return
    
    # Check if file is uploaded
    if not uploaded_file:
        st.info("👈 Please upload a product catalog PDF from the sidebar to get started.")
        
        # Show example
        st.subheader("💡 Example Use Case")
        st.markdown("""
        **Scenario**: You're a Retail Pricing Manager and want to check if your Sony headphones are competitively priced.
        
        **You ask**: *"Is our Sony WH-1000XM5 Headphones price competitive?"*
        
        **The Agent**:
        1. Searches your internal catalog → Finds: $450.00
        2. Searches live web → Finds: Market average ~$348
        3. Analyzes the gap → Recommends: Price reduction to stay competitive
        
        **Result**: Data-driven pricing decision in seconds! 🚀
        """)
        return
    
    # Initialize session state for chat history
    if "messages" not in st.session_state:
        st.session_state.messages = []
    
    # Cache the retriever to avoid reloading on every interaction
    @st.cache_resource
    def load_retriever(file_content, file_name):
        """Load and cache the retriever from uploaded PDF."""
        # Save uploaded file to temporary location
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(file_content)
            tmp_path = tmp_file.name
        
        try:
            retriever = get_retriever(tmp_path)
            return retriever
        finally:
            # Clean up temp file
            if os.path.exists(tmp_path):
                os.unlink(tmp_path)
    
    # Load retriever
    try:
        with st.spinner("📚 Processing your catalog..."):
            retriever = load_retriever(uploaded_file.read(), uploaded_file.name)
        st.success(f"✅ Catalog loaded: {uploaded_file.name}")
    except Exception as e:
        st.error(f"❌ Error loading catalog: {str(e)}")
        return
    
    # Initialize LLM
    try:
        llm = get_llm()
    except Exception as e:
        st.error(f"❌ Error initializing LLM: {str(e)}")
        return
    
    # Create tools
    try:
        # RAG tool - using custom wrapper to avoid input key issues
        def search_catalog(query: str) -> str:
            """Search the internal product catalog for pricing information."""
            try:
                docs = retriever.get_relevant_documents(query)
                if not docs:
                    return "No relevant information found in the catalog."
                
                # Format the results
                results = []
                for i, doc in enumerate(docs, 1):
                    results.append(f"Result {i}:\n{doc.page_content}\n")
                return "\n".join(results)
            except Exception as e:
                return f"Error searching catalog: {str(e)}"
        
        from langchain.tools import Tool
        retriever_tool = Tool(
            name="Internal_Knowledge",
            func=search_catalog,
            description=(
                "Search the internal product catalog for pricing information. "
                "Use this to find our company's prices for products. "
                "Input should be a product name or description."
            )
        )
        
        # Web search tool
        search_tool = get_search_tool()
        
        tools = [retriever_tool, search_tool]
    except Exception as e:
        st.error(f"❌ Error creating tools: {str(e)}")
        return
    
    # Select prompt based on mode
    mode_prompt = CONCISE_PROMPT if response_mode == "Concise" else DETAILED_PROMPT
    
    # Combine system prefix with mode-specific prompt
    full_system_message = f"{AGENT_SYSTEM_PREFIX}\n\n{mode_prompt}"
    
    # Initialize agent
    try:
        # Using CONVERSATIONAL_REACT_DESCRIPTION for better compatibility
        from langchain.memory import ConversationBufferMemory
        memory = ConversationBufferMemory(memory_key="chat_history")
        
        agent = initialize_agent(
            tools=tools,
            llm=llm,
            agent=AgentType.CONVERSATIONAL_REACT_DESCRIPTION,
            verbose=True,
            handle_parsing_errors=True,
            max_iterations=3,
            early_stopping_method="generate",
            memory=memory,
            agent_kwargs={
                "prefix": full_system_message
            }
        )
    except Exception as e:
        st.error(f"❌ Error initializing agent: {str(e)}")
        return
    
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # Chat input
    if prompt := st.chat_input("Ask about product pricing... (e.g., 'Is our Sony headphone price competitive?')"):
        # Add user message to chat history
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Display user message
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # Generate response
        with st.chat_message("assistant"):
            with st.spinner("🤔 Analyzing prices..."):
                try:
                    response = agent.run(prompt)
                    st.markdown(response)
                    
                    # Add assistant response to chat history
                    st.session_state.messages.append({"role": "assistant", "content": response})
                except Exception as e:
                    error_msg = f"❌ Error: {str(e)}"
                    st.error(error_msg)
                    st.session_state.messages.append({"role": "assistant", "content": error_msg})

if __name__ == "__main__":
    main()
