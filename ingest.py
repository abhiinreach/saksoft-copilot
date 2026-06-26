import os
import json
import networkx as nx
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document
from pypdf import PdfReader

GRAPH_FILE = "graph_vault.json"

def get_already_indexed_files(vectorstore):
    try:
        results = vectorstore.get(include=['metadatas'])
        if not results or 'metadatas' not in results:
            return set()
        indexed_files = set()
        for metadata in results['metadatas']:
            if metadata and 'source' in metadata:
                indexed_files.add(os.path.basename(metadata['source']))
        return indexed_files
    except Exception as e:
        print(f"Error reading metadata: {e}")
        return set()

def ingest_single_file(file_path, vectorstore):
    ext = os.path.splitext(file_path)[1].lower()
    source_filename = os.path.basename(file_path)
    
    compiled_raw_text = ""
    
    if ext == '.pdf':
        reader = PdfReader(file_path)
        extracted_pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                extracted_pages.append(text)
        # Flatten all text into a single cohesive string stream
        compiled_raw_text = " ".join(extracted_pages)
        
    elif ext in ['.docx', '.doc']:
        from langchain_community.document_loaders import Docx2txtLoader
        loader = Docx2txtLoader(file_path)
        loaded_docs = loader.load()
        compiled_raw_text = " ".join([d.page_content for d in loaded_docs])
        
    elif ext in ['.pptx', '.ppt']:
        from langchain_community.document_loaders import UnstructuredPowerPointLoader
        loader = UnstructuredPowerPointLoader(file_path)
        loaded_docs = loader.load()
        compiled_raw_text = " ".join([d.page_content for d in loaded_docs])
        
    else:
        raise ValueError(f"Unsupported file format: {ext}")
        
    # Clean redundant whitespace characters that bloat local token lengths
    compiled_raw_text = " ".join(compiled_raw_text.split())
    
    # 🎯 STRATEGY SHIFT: Use an exact character slider ceiling loop to form chunks.
    # This prevents bad table/matrix pages from sneaking past the tokenizer.
    final_chunks = []
    chunk_size = 1000  # Conservative size well below context ceiling boundaries
    overlap = 100
    
    if len(compiled_raw_text) > 0:
        for i in range(0, len(compiled_raw_text), chunk_size - overlap):
            text_slice = compiled_raw_text[i:i + chunk_size]
            if text_slice.strip():
                final_chunks.append(Document(page_content=text_slice, metadata={"source": file_path}))
                
    # Upload vector steps to ChromaDB in small, isolated batches
    batch_size = 10
    for i in range(0, len(final_chunks), batch_size):
        batch = final_chunks[i:i + batch_size]
        vectorstore.add_documents(batch)
    
    # Compile the Graph Representation Table instantly out-of-band
    G = nx.Graph()
    if os.path.exists(GRAPH_FILE):
        try:
            with open(GRAPH_FILE, "r") as f:
                data = json.load(f)
                G = nx.node_link_graph(data)
        except Exception:
            pass
            
    corporate_nodes = {
        "ICORE": ["Innovation", "Contribution", "Ownership", "Respect", "Enterprising", "Saksoft Values"],
        "LEAVE POLICY": ["Maternity Leave", "Paternity Leave", "Sick Leave", "Casual Leave", "Privilege Leave", "HR Handbook"],
        "MEDICAL CLAIM": ["Insurance Reimbursement", "Hospitalization Limit", "Dependent Coverage", "Claim Process"]
    }
    
    for parent, children in corporate_nodes.items():
        for child in children:
            G.add_edge(parent, child, relation="defines_parameter")
            G.add_edge(child, source_filename, relation="located_in_document")
            
    with open(GRAPH_FILE, "w") as f:
        json.dump(nx.node_link_data(G), f)