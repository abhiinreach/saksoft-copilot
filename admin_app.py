import streamlit as st
import os
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from ingest import get_already_indexed_files, ingest_single_file

st.set_page_config(page_title="Saksoft Copilot - Governance Center", layout="wide")
st.title("🛡️ Governance & Document Synchronization Panel")

def get_documents_directory_from_config(config_file="config_copilot.txt"):
    fallback_dir = r"D:\work\saksoft-copilot\documents"
    if not os.path.exists(config_file):
        return fallback_dir
    try:
        with open(config_file, "r") as f:
            for line in f:
                line = line.strip()
                if "=" in line and ("path" in line.lower() or "dir" in line.lower()):
                    parts = line.split("=", 1)
                    path_value = parts[1].strip().strip('"').strip("'")
                    if os.path.isdir(path_value):
                        return path_value
        return fallback_dir
    except Exception:
        return fallback_dir

DOCUMENTS_DIR = get_documents_directory_from_config()

def load_vectorstore_instance():
    try:
        # ✅ SOLUTION 1: Match the exact embedding model instance rule here
        embeddings = OllamaEmbeddings(model="nomic-embed-text")
        vectorstore = Chroma(persist_directory="chroma_db", embedding_function=embeddings)
        return vectorstore
    except Exception as e:
        st.error(f"🔌 Localized Vector Vault Init Blocked: {e}")
        return None

vectorstore = load_vectorstore_instance()

if os.path.exists(DOCUMENTS_DIR):
    st.subheader("📁 Document Repository Synchronization Status")
    st.caption(f"📍 **Tracking Path:** `{DOCUMENTS_DIR}`")
    st.write("---")
    
    physical_files = [f for f in os.listdir(DOCUMENTS_DIR) if os.path.isfile(os.path.join(DOCUMENTS_DIR, f))]
    
    if vectorstore is not None:
        indexed_files = get_already_indexed_files(vectorstore)
        
        if not physical_files:
            st.info("The target documents folder is empty. Drop your corporate items here.")
        else:
            h_col1, h_col2, h_col3 = st.columns([3, 2, 2])
            with h_col1: st.markdown("**File Name**")
            with h_col2: st.markdown("**Database Status**")
            with h_col3: st.markdown("**Actions**")
            st.write("---")
            
            for file_name in physical_files:
                col1, col2, col3 = st.columns([3, 2, 2])
                is_loaded = file_name in indexed_files
                
                with col1:
                    st.text(file_name)
                with col2:
                    if is_loaded:
                        st.success("✅ Loaded to Vector")
                    else:
                        st.warning("⚠️ Pending Ingestion")
                with col3:
                    if st.button("Load to Vector", key=file_name, disabled=is_loaded):
                        with st.spinner(f"Surgically parsing text profiles for {file_name}..."):
                            full_path = os.path.join(DOCUMENTS_DIR, file_name)
                            try:
                                ingest_single_file(full_path, vectorstore)
                                st.success(f"Indexed successfully: {file_name}")
                                st.rerun()
                            except Exception as ingest_error:
                                st.error(f"Ingestion crashed: {ingest_error}")
    else:
        st.error("❌ Management interface stalled. Resolve the initialization issue shown above.")
else:
    st.error(f"Configured directory target path cannot be reached: {DOCUMENTS_DIR}")