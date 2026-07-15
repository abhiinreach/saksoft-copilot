import os
import json
import pickle
import networkx as nx
from langchain_community.llms import Ollama
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader, UnstructuredPowerPointLoader, Docx2txtLoader
from langchain_experimental.graph_transformers import LLMGraphTransformer

llm = Ollama(model="llama3.2", base_url="http://localhost:11434")

def load_documents_dir_from_config(config_path="config_copilot.txt"):
    if not os.path.exists(config_path):
        return "./documents"
    with open(config_path, "r") as f:
        for line in f:
            if line.startswith("DOCUMENTS_DIR="):
                return line.split("DOCUMENTS_DIR=")[1].strip()
    return "./documents"

def load_documents_from_folder(folder_path):
    documents = []
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
        print(f"📁 Created missing folder path: {os.path.abspath(folder_path)}")
        return documents

    for file in os.listdir(folder_path):
        ext = os.path.splitext(file)[1].lower()
        full_path = os.path.join(folder_path, file)
        absolute_path = os.path.abspath(full_path)
        
        try:
            if ext == ".pdf":
                loader = PyPDFLoader(full_path)
            elif ext == ".pptx":
                loader = UnstructuredPowerPointLoader(full_path)
            elif ext == ".docx":
                loader = Docx2txtLoader(full_path)
            else:
                continue
                
            documents.extend(loader.load())
            print(f"📄 Successfully unpacked file track from file path: {absolute_path}")
        except Exception as e:
            print(f"❌ Error compiling source layout at file path {absolute_path}: {str(e)}")
            
    return documents

def main():
    print("🚀 Starting Saksoft Copilot Schema-Driven Graph Ingestion...")
    
    target_docs_dir = load_documents_dir_from_config("config_copilot.txt")
    raw_docs = load_documents_from_folder(target_docs_dir)
    if not raw_docs:
        print("⚠️ No raw data files identified inside destination source paths. Ingestion terminated.")
        return

    text_splitter = RecursiveCharacterTextSplitter(chunk_size=3000, chunk_overlap=300)
    split_documents = text_splitter.split_documents(raw_docs)
    print(f"✂️ Sliced content into {len(split_documents)} optimized text segments.")

    if not os.path.exists("ontology_schema.json"):
        print("❌ Critical Error: 'ontology_schema.json' not found. Run discover_schema.py first.")
        return
        
    with open("ontology_schema.json", "r") as f:
        schema = json.load(f)

    # 🟢 CRITICAL DEFENSIVE FIX: Scan for common schema alternate keys with clear fallbacks
    allowed_nodes = schema.get("classes", schema.get("nodes", schema.get("entities", ["Policy", "Department", "Value", "Metric", "Role", "Benefit"])))
    allowed_relationships = schema.get("relationships", schema.get("edges", ["DEFINES_PARAMETER", "EVALUATES_ADHERENCE_TO", "MANAGES", "GOVERNS", "APPLIES_TO", "IS_SUB_CLASS_OF", "RESTRICTED_TO"]))

    print(f"📋 Enforcing Extracted Schema Boundaries -> Nodes: {allowed_nodes} | Edges: {allowed_relationships}")

    # Instantiate Schema Guided Transformer safely
    graph_transformer = LLMGraphTransformer(
        llm=llm,
        allowed_nodes=allowed_nodes,
        allowed_relationships=allowed_relationships
    )

    G = nx.MultiDiGraph()
    
    # Dynamically Seed Taxonomy Baselines using a safe list get pass
    taxonomy_list = schema.get("taxonomy_baselines", [])
    for rule in taxonomy_list:
        if "source" in rule and "target" in rule:
            G.add_edge(rule["source"], rule["target"], relation=rule.get("relation", "IS_SUB_CLASS_OF"))

    total_chunks = len(split_documents)
    parsed_successfully = 0
    
    print("🕸️ Extracting entities under Ontological Schema boundaries...")
    for idx, chunk in enumerate(split_documents):
        origin_file_path = os.path.abspath(chunk.metadata.get("source", "unknown"))
        
        try:
            graph_doc = graph_transformer.convert_to_graph_documents([chunk])
            for doc in graph_doc:
                for node in doc.nodes:
                    node_type = str(node.type) if node.type is not None else "Entity"
                    G.add_node(node.id, type=node_type)
                for edge in doc.relationships:
                    G.add_edge(edge.source.id, edge.target.id, relation=edge.type)
                    
            parsed_successfully += 1
            print(f"⏳ Processed Chunk {idx + 1}/{total_chunks} from file path: {origin_file_path} [Success]")
        except Exception:
            print(f"⚠️ Warning: Skipped Chunk {idx + 1}/{total_chunks} due to parsing structural anomaly.")
            continue

    output_graph_db_path = "./graph_db/knowledge_graph.pkl"
    os.makedirs("./graph_db", exist_ok=True)
    with open(output_graph_db_path, "wb") as f:
        pickle.dump(G, f)
        
    print(f"✅ Ingestion complete! Master knowledge structure saved to file path: {os.path.abspath(output_graph_db_path)}")

if __name__ == "__main__":
    main()