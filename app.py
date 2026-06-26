import streamlit as st
import os
import json
import requests
import networkx as nx
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_classic.chains import RetrievalQA
from langchain_community.llms import Ollama

st.set_page_config(page_title="Saksoft Copilot - Graph RAG Portal", layout="wide")
GRAPH_FILE = "graph_vault.json"

def is_ollama_running():
    try:
        response = requests.get("http://localhost:11434/", timeout=2)
        return response.status_code == 200
    except requests.exceptions.ConnectionError:
        return False

def get_graph_context(user_query):
    """
    Queries the localized NetworkX file map to fetch adjacent nodes and linkages.
    """
    if not os.path.exists(GRAPH_FILE):
        return ""
    try:
        with open(GRAPH_FILE, "r") as f:
            G = nx.node_link_graph(json.load(f))
        
        matched_context = []
        for node in G.nodes():
            if str(node).lower() in user_query.lower():
                for neighbor in G.neighbors(node):
                    rel = G[node][neighbor].get("relation", "connected_to")
                    matched_context.append(f"Entity Link: [{node}] --({rel})--> [{neighbor}]")
        return "\n".join(matched_context)
    except Exception:
        return ""

st.title("🕸️ Saksoft Copilot Graph RAG Search Portal")
st.caption("Active Enterprise Hybrid Search Engine: Knowledge Graphs + High-Dimensional Vectors")
st.write("---")

st.sidebar.header("🔐 Identity & Access Management")
user_role = st.sidebar.selectbox("Select Simulation Profile Role:", ["Employee", "Manager", "Admin", "HR-Specialist"])
st.sidebar.info(f"Active Filtering Profile: **{user_role}**")

if not is_ollama_running():
    st.error("❌ Connection Failure: Ollama server is offline.")
else:
    try:
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
        
        # Direct initialization passing num_ctx as a standard top-level parameter to process both RAG fields safely
        llm = Ollama(model="llama3.1", num_ctx=16384)
        
        retriever = vectorstore.as_retriever(search_kwargs={"filter": {"role_visibility": user_role}})
        
        st.subheader("🔍 Query Your Enterprise Knowledge Vault")
        user_query = st.text_input("Enter your request:")
        
        if user_query:
            with st.spinner("Executing Graph RAG Hybrid traversal Loops..."):
                # 🚨 OLD BROKEN LINE:
                # vector_docs = retriever.get_relevant_documents(user_query)
                
                # 🎯 FIXED LINE: Use .invoke() for modern LangChain retrievers!
                vector_docs = retriever.invoke(user_query)
                vector_context = "\n".join([doc.page_content for doc in vector_docs])
                
                # 2. Fetch Structured Relationship Nodes
                graph_context = get_graph_context(user_query)
                
                # 3. Combine both context boundaries
                master_context = f"--- VECTOR DATA ---\n{vector_context}\n\n--- KNOWLEDGE GRAPH DATA ---\n{graph_context}"
                
                prompt = (
                    f"Synthesize an answer for the question below using both raw document passages "
                    f"and structured entity relationship paths if available.\n\nContext:\n{master_context}\n\n"
                    f"Question: {user_query}\nAnswer:"
                )
                
                response = llm.invoke(prompt)
                
                # 1. Invoke local llama3.1 with master prompt matrix
                response = llm.invoke(prompt)
                
                # ✨ Clean Executive Interface: Only show the direct answer to the user
                st.markdown("### 🎯 Copilot Response")
                st.write(response)
                
                st.write("---")
                
                # 📚 Collapsible Technical Sandbox: All raw paths and graph lines live here out of sight
                with st.expander("📚 View Engineering & Retrieval Audit Logs"):
                    st.info("💡 Note: This debugging panel is exposed for leadership architectural validation metrics.")
                    
                    # Section A: Display Structured Graph Nodes
                    if graph_context:
                        st.markdown("**1. Graph Entity Clusters Traversed:**")
                        st.code(graph_context, language="text")
                        
                    # Section B: Display Vector Paths & Snippets
                    st.markdown("**2. High-Dimensional Vector Passages Retrieved:**")
                    for idx, doc in enumerate(vector_docs):
                        # Extract clean absolute system path strings
                        raw_source_path = doc.metadata.get('source', 'Unknown Vault Node')
                        clean_filename = os.path.basename(raw_source_path)
                        
                        st.caption(f"**Chunk {idx+1} Source File:** `{clean_filename}`")
                        st.caption(f"*Full Path:* `{raw_source_path}`")
                        st.write(doc.page_content[:400] + "...")
                        st.write("---")
                        
    except Exception as e:
        st.error(f"Failed to bootstrap localized graph vault engine parameters: {e}")