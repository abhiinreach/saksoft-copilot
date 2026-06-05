import streamlit as st
import os
from langchain_chroma import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.llms import Ollama
from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate

# 1. Page Configuration & Professional Title Styling
st.set_page_config(page_title="Saksoft Copilot", page_icon="🤖", layout="wide")

# BRANDING & CORPORATE STYLING INJECTION (Saksoft Premium UI)
st.markdown("""
    <style>
        /* Main App Background & Font Settings */
        html, body, [data-testid="stAppViewContainer"] {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f6f9;
        }
        
        /* Top Branded Header Bar (High Contrast Solid Corporate Navy) */
        .saksoft-header {
            background-color: #0a2540;
            padding: 24px 30px;
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 30px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.05);
            border-bottom: 3px solid #107acc; /* Solid Blue Accent Border */
        }
        
        /* Logo Badge Layout */
        .logo-container {
            display: flex;
            align-items: center;
            gap: 20px;
        }
        
        .saksoft-logo-placeholder {
            background-color: #ffffff;
            color: #0a2540;
            font-weight: 800;
            font-size: 22px;
            padding: 6px 16px;
            border-radius: 4px;
            letter-spacing: 1px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }
        
        /* Enhanced High-Contrast Text Styling */
        .saksoft-title {
            color: #ffffff !important;
            margin: 0;
            font-size: 28px;
            font-weight: 700;
            letter-spacing: 0.5px;
            text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
        }
        
        .saksoft-tagline {
            color: #ffffff !important;
            font-size: 14px;
            margin: 3px 0 0 0;
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 1px;
            opacity: 0.9; /* Clean, highly readable white text */
        }
        
        /* Sidebar Styling Refinements */
        [data-testid="stSidebar"] {
            background-color: #ffffff;
            border-right: 1px solid #e2e8f0;
        }
        
        /* Chat Input Area Enhancements */
        .stTextInput input {
            border-radius: 6px !important;
            border: 1px solid #cbd5e1 !important;
            padding: 12px 15px !important;
        }
    </style>
    
    <div class="saksoft-header">
        <div class="logo-container">
            <div class="saksoft-logo-placeholder">SAKSOFT</div>
            <div>
                <h1 class="saksoft-title">Copilot</h1>
                <p class="saksoft-tagline">Enterprise RAG Intelligence Node</p>
            </div>
        </div>
        <div style="color: #ffffff; font-size: 13px; text-align: right; line-height: 1.5; font-weight: 500;">
            <span style="opacity: 0.7;">Environment:</span> Local Sandbox v1.2<br>
            <span style="color: #4ade80;">● Status: Secure / Offline</span>
        </div>
    </div>
""", unsafe_allow_html=True)

# 2. Sidebar: Simulating Saksoft Portal Authentication Context
st.sidebar.header("🔐 Portal Auth Session")
st.sidebar.markdown("---")
st.sidebar.write("Simulating authenticated parameters inherited directly from the Saksoft Internal Portal.")

# AUTOMATED WINDOWS PROFILE DETECTION
try:
    windows_username = os.getlogin()
except Exception:
    windows_username = os.environ.get("USERNAME", "Abhilash Bose")

# MS Teams/Graph Directory Toggle for Showcase Demo
ms_graph_mode = st.sidebar.toggle("🌐 Simulate Active MS Teams Directory Sync")

if ms_graph_mode:
    st.sidebar.caption("⚡ **Live Sync Token Initialized:** Querying Microsoft Graph GraphServiceClient wrapper...")
    with st.sidebar.expander("👁️ View Production Integration Code", expanded=True):
        st.code(
            "from msgraph import GraphServiceClient\n\n"
            "# 1. Read corporate token from session\n"
            "graph_client = GraphServiceClient(credential)\n\n"
            "# 2. Request active user profile\n"
            "user = await graph_client.me.get()\n\n"
            "# 3. Pull manager node directly from Entra/Teams\n"
            "manager = await graph_client.me.manager.get()\n"
            "print(f'Reporting Manager: {manager.display_name}')",
            language="python"
        )
    mock_profiles = [
        {"name": f"{windows_username} (Teams Synced)", "id": "SAK-PRODUCTION", "manager": "<TBU after LDAP integration>", "manager_email": "sarah.smith@saksoft.com"}
    ]
else:
    mock_profiles = [
        {"name": f"{windows_username} (Network Session)", "id": "SAK-LOCAL", "manager": "..waiting for LDAP integration..", "manager_email": "ldap.mgr@saksoft.com"},
        {"name": "Priyanjali Das", "id": "SAK-1842", "manager": "Rajesh Kumar", "manager_email": "rajesh.kumar@saksoft.com"}
    ]

selected_name = st.sidebar.selectbox(
    "Active Employee Profile (Demo):",
    options=[p["name"] for p in mock_profiles]
)

current_user = next(p for p in mock_profiles if p["name"] == selected_name)

st.sidebar.success(f"**User:** {current_user['name']}")
st.sidebar.info(f"**Reporting Manager:** {current_user['manager']}")


# 3. Initialize Resources (Local Vector DB & Local LLM)
@st.cache_resource
def load_rag_system():
    persist_dir = "./chroma_db_win"
    if not os.path.exists(persist_dir):
        st.error("❌ Vector database directory not found. Please ensure ingest.py ran successfully.")
        return None
    
    embeddings = HuggingFaceEmbeddings(model_name="BAAI/bge-small-en-v1.5")
    vector_store = Chroma(persist_directory=persist_dir, embedding_function=embeddings)
    retriever = vector_store.as_retriever(search_kwargs={"k": 5}) 
    llm = Ollama(model="llama3.1")
    return retriever, llm

try:
    retriever, llm = load_rag_system()
except Exception as e:
    st.error(f"Error loading system components: {e}")
    st.stop()


# 4. Prompt Engineering & System Guardrails (With Aggressive Summarization)
system_instruction = (
    "You are 'Saksoft-copilot', an intelligent, highly concise internal HR assistant for Saksoft. "
    "Your objective is to answer employee queries using ONLY the provided context below.\n\n"
    "CRITICAL RESPONSE FORMATTING RULES:\n"
    "1. Do not copy paste long text walls. Extract and summarize the core points.\n"
    "2. If the user asks about multiple values, pillars, or items (like iCore values), you MUST "
    "summarize all 5 items (Innovation, Customer Focus, Openness, Respect, Enterprising) cleanly, "
    "keeping the entire response highly summary-focused and under a brief reading limit.\n"
    "3. Keep your tone professional, supportive, and to-the-point.\n"
    "4. If the answer cannot be found within the context, state politely that you do not know.\n\n"
    "Context:\n{context}"
)
prompt_template = ChatPromptTemplate.from_messages([
    ("system", system_instruction),
    ("human", "{input}"),
])

document_chain = create_stuff_documents_chain(llm, prompt_template)
rag_pipeline = create_retrieval_chain(retriever, document_chain)


# 5. User UI & Chat Interaction Loop
user_query = st.text_input("Ask any question regarding your Saksoft Life in English:")

if user_query:
    with st.spinner("Analyzing handbook context locally..."):
        try:
            execution_response = rag_pipeline.invoke({"input": user_query})
            st.markdown("### 💡 Saksoft-Copilot Response")
            st.write(execution_response["answer"])
                    
        except Exception as query_error:
            st.error(f"Execution Error. Make sure Ollama is currently running in your terminal background. Details: {query_error}")


# ====================================================================
# 🗃️ KNOWLEDGE BASE INVENTORY & DOCUMENTATION PORTAL
# ====================================================================
st.sidebar.markdown("---")
st.sidebar.subheader("📚 Active Knowledge Base Vault")

@st.dialog("📚 Complete Vector Database Inventory", width="large")
def show_inventory_modal(files_list):
    st.write("The following corporate documents are currently parsed, vectorized, and live inside your offline local database storage:")
    st.markdown("---")
    
    if files_list:
        for idx, file in enumerate(sorted(files_list)):
            st.markdown(f"**{idx + 1}.** 📄 `{file}`")
    else:
        st.warning("⚠️ No documents detected in the vector index cache.")
        
    st.markdown("---")
    st.caption("To index new policy parameters, drop PDFs into your 'documents/' folder and run 'python ingest.py'.")

if st.sidebar.button("📋 View Ingested Inventory", use_container_width=True):
    indexed_files = set()
    try:
        db_data = retriever.vectorstore.get(include=['metadatas'])
        for metadata in db_data['metadatas']:
            if 'source' in metadata:
                file_name = os.path.basename(metadata['source'])
                indexed_files.add(file_name)
    except Exception as db_err:
        st.sidebar.error(f"Could not read index assets: {db_err}")
        
    show_inventory_modal(indexed_files)

# 3. Documentation Helpdesk Link (PDF Downloader)
st.sidebar.markdown("---")
st.sidebar.subheader("ℹ️ Documentation Helpdesk")

pdf_path = "Saksoft_Copilot_User_Guide.pdf"

if os.path.exists(pdf_path):
    with open(pdf_path, "rb") as file_asset:
        pdf_bytes = file_asset.read()
        
    st.sidebar.download_button(
        label="💡 How to Use Copilot (PDF)",
        data=pdf_bytes,
        file_name="Saksoft_Copilot_User_Guide.pdf",
        mime="application/pdf",
        use_container_width=True
    )
else:
    st.sidebar.info("ℹ️ Run 'python generate_guide.py' to initialize the onboarding guide link asset.")