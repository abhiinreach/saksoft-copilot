import os
import json
import re
from langchain_community.llms import Ollama
from langchain_community.document_loaders import PyPDFLoader, UnstructuredPowerPointLoader, Docx2txtLoader

# Initialize Local Inference Engine on Default Ollama Endpoint
llm = Ollama(model="llama3.2", base_url="http://localhost:11434")

def load_documents_dir_from_config(config_path="config_copilot.txt"):
    """
    Parses the configuration file to dynamically extract the DOCUMENTS_DIR path string.
    """
    if not os.path.exists(config_path):
        print(f"⚠️ Configuration file '{config_path}' missing! Falling back to standard fallback directory path.")
        return "./documents"
        
    with open(config_path, "r") as f:
        for line in f:
            if line.startswith("DOCUMENTS_DIR="):
                return line.split("DOCUMENTS_DIR=")[1].strip()
                
    return "./documents"

def extract_macro_structural_footprint(folder_path):
    """
    Slices only the high-level outline metadata (ToC/First pages) 
    of massive multi-format backlogs to build a fast conceptual summary.
    Returns the string footprint and a list of successfully read files.
    """
    catalog_summary = []
    analyzed_files = []
    
    if not os.path.exists(folder_path):
        print(f"❌ Error: Target documents directory path not found: {os.path.getsize(folder_path)}")
        return "", analyzed_files

    files_list = [f for f in os.listdir(folder_path) if os.path.splitext(f)[1].lower() in [".pdf", ".pptx", ".docx"]]
    
    for file in files_list:
        ext = os.path.splitext(file)[1].lower()
        full_path = os.path.join(folder_path, file)
        
        try:
            if ext == ".pdf":
                loader = PyPDFLoader(full_path)
                docs = loader.load()
            elif ext == ".pptx":
                loader = UnstructuredPowerPointLoader(full_path)
                docs = loader.load()
            elif ext == ".docx":
                loader = Docx2txtLoader(full_path)
                docs = loader.load()
                
            # Grab just the top context window material (first few pages/slides)
            sample_text = " ".join([d.page_content for d in docs[:3]])[:4000]
            catalog_summary.append(f"--- START DOCUMENT: {file} ---\n{sample_text}\n--- END DOCUMENT ---")
            
            # 🟢 Track the file as successfully analyzed
            analyzed_files.append(file)
            print(f"🔍 Analyzed structural outline from: {file}")
            
        except Exception as e:
            print(f"⚠️ Warning: Could not extract layout from {file}. Details: {str(e)}")
            continue
            
    return "\n\n".join(catalog_summary), analyzed_files

def main():
    print("🚀 Starting Saksoft Copilot Graph RAG Schema Discovery Pipeline...")
    
    # 1. Fetch folder path from shared configuration file
    doc_folder = load_documents_dir_from_config("config_copilot.txt")
    print(f"📁 Target Folder Source: {doc_folder}")
    
    # 2. Extract structural layouts and capture the source list
    footprint_text, files_used = extract_macro_structural_footprint(doc_folder)
    
    if not files_used:
        print("⚠️ No valid files were successfully processed. Exiting.")
        return

    # 3. Request LLM schema generation
    print("🕸️ Prompting Llama 3.2 to deduce enterprise relationships...")
    
    prompt = (
        "You are an expert enterprise data architect building a corporate Knowledge Graph ontology layout. "
        "Analyze the structural text excerpts provided below and generate a standardized, clean ontology schema map "
        "returned STRICTLY as a raw valid JSON object with three precise keys:\n"
        "1. 'classes': array of core node category classifications (e.g. ['Policy', 'Role', 'Department'])\n"
        "2. 'relationships': array of legal edge mappings (e.g. ['GOVERNS', 'APPLIES_TO'])\n"
        "3. 'taxonomy_baselines': array of objects mapping simple structural child relationships using format "
        "[{'source': 'Child', 'target': 'Parent', 'relation': 'IS_SUB_CLASS_OF'}]\n\n"
        f"Excerpts:\n{footprint_text}\n\n"
        "Do not include any conversational commentary, markdown wrappers, or explanations. Return ONLY raw valid JSON text."
    )
    
    response_raw = llm.invoke(prompt)

    # 4. Clean JSON and Save
    try:
        clean_json = response_raw.strip()
        if "```json" in clean_json:
            clean_json = clean_json.split("```json")[1].split("```")[0].strip()
        elif "```" in clean_json:
            clean_json = clean_json.split("```")[1].split("```")[0].strip()

        parsed_schema = json.loads(clean_json)
        
        output_schema_path = "ontology_schema.json"
        with open(output_schema_path, "w") as schema_file:
            json.dump(parsed_schema, schema_file, indent=2)
            
        # 🟢 5. TELEMETRY OUTPUT PRINT PASS
        print("\n===================================================================")
        print("🎯 ONTOLOGY GENERATION REPORT SUCCESSFUL")
        print("===================================================================")
        print(f"📝 Target Destination Path: {os.path.abspath(output_schema_path)}")
        print(f"📂 Total Active Source Files Used to Compile this Schema: {len(files_used)}")
        print("-------------------------------------------------------------------")
        for idx, filename in enumerate(files_used, start=1):
            print(f"  {idx}. {filename}")
        print("-------------------------------------------------------------------")
        print(f"📊 Discovered Node Classes: {parsed_schema.get('classes', [])}")
        print(f"🕸️ Discovered Permitted Edges: {parsed_schema.get('relationships', [])}")
        print("===================================================================\n")
        
    except Exception as parse_err:
        print("\n❌ Failed to decode compliant JSON data structures from LLM outflux.")
        print(f"Internal decoder details: {str(parse_err)}")
        print("Raw text trace was:\n", response_raw)

if __name__ == "__main__":
    main()