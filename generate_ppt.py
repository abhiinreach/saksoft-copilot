import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_saksoft_deck(filename="Saksoft_Copilot_Showcase.pptx"):
    prs = Presentation()
    prs.slide_width = Inches(13.33)  # Standard 16:9 Widescreen layout
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # Use a clean blank sheet layout to override standard themes
    
    # --- DESIGN SYSTEM & BRANDING COLOR CODES ---
    NAVY = RGBColor(10, 37, 64)       # Deep Executive Corporate Navy Blue (#0a2540)
    WHITE = RGBColor(255, 255, 255)   # Crisp White text / foreground surfaces
    SLATE = RGBColor(71, 85, 105)     # Steel Slate descriptive sub-elements (#475569)
    ACCENT = RGBColor(16, 122, 204)   # Vibrant Blue Accent divider rule line (#107acc)
    CRIMSON = RGBColor(153, 27, 27)   # Warning Crimson for limitations (#991b1b)
    CHARCOAL = RGBColor(30, 41, 59)   # Dark body font for high reading legibility
    
    def apply_solid_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    def add_standard_header(slide, title_text, tagline_text="Saksoft Copilot Implementation Node", is_dark_bg=False):
        # Header Title Field Box
        tx_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.4), Inches(11.8), Inches(0.8))
        tf = tx_box.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = title_text
        p.font.name = 'Segoe UI'
        p.font.size = Pt(28)
        p.font.bold = True
        p.font.color.rgb = WHITE if is_dark_bg else NAVY
        
        # Sub-Tagline Field Box
        tag_box = slide.shapes.add_textbox(Inches(0.75), Inches(1.1), Inches(11.8), Inches(0.4))
        tf_tag = tag_box.text_frame
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = tagline_text
        p_tag.font.name = 'Segoe UI'
        p_tag.font.size = Pt(11)
        p_tag.font.color.rgb = ACCENT if is_dark_bg else SLATE
        
        # Branded accent horizontal line divider rule
        shape = slide.shapes.add_shape(
            1, Inches(0.75), Inches(1.6), Inches(11.8), Inches(0.04) # 1 = MSO_SHAPE.RECTANGLE
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = ACCENT
        shape.line.color.rgb = ACCENT

    # ====================================================================
    # SLIDE 1: TITLE SLIDE (Premium Dark Theme Opening)
    # ====================================================================
    slide1 = prs.slides.add_slide(blank_layout)
    apply_solid_background(slide1, NAVY)
    
    # White SAKSOFT Branding Emblem block
    logo_box = slide1.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(3.0), Inches(0.6))
    tf_l = logo_box.text_frame
    p_l = tf_l.paragraphs[0]
    p_l.text = "SAKSOFT"
    p_l.font.name = 'Segoe UI'
    p_l.font.size = Pt(24)
    p_l.font.bold = True
    p_l.font.color.rgb = WHITE
    
    # Large Main Title
    title_box = slide1.shapes.add_textbox(Inches(0.75), Inches(2.8), Inches(11.5), Inches(1.2))
    tf_t = title_box.text_frame
    p_t = tf_t.paragraphs[0]
    p_t.text = "Copilot Architecture"
    p_t.font.name = 'Segoe UI'
    p_t.font.size = Pt(48)
    p_t.font.bold = True
    p_t.font.color.rgb = WHITE
    
    # Subtitle Context Description
    sub_box = slide1.shapes.add_textbox(Inches(0.75), Inches(4.1), Inches(11.5), Inches(0.5))
    tf_s = sub_box.text_frame
    p_s = tf_s.paragraphs[0]
    p_s.text = "Secure, Offline Enterprise RAG Intelligence Node for Internal Policy Discovery"
    p_s.font.name = 'Segoe UI'
    p_s.font.size = Pt(16)
    p_s.font.color.rgb = ACCENT

    # ====================================================================
    # SLIDE 2: PROJECT SCOPE & OBJECTIVES
    # ====================================================================
    slide2 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide2, "🎯 Project Scope & Objectives")
    
    # Left Column Data (The Core Problem Vector)
    left_box = slide2.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(5.6), Inches(4.5))
    tf_left = left_box.text_frame
    tf_left.word_wrap = True
    p1 = tf_left.paragraphs[0]
    p1.text = "The Internal Bottlenecks"
    p1.font.size = Pt(18)
    p1.font.bold = True
    p1.font.color.rgb = NAVY
    p1.space_after = Pt(14)
    
    problems = [
        "Manual Content Search: Staff lose valuable operational cycles digging through dense, multi-page policy document arrays.",
        "Data Leakage Hazard: Uploading internal manuals or HR guidelines into public AI frameworks creates data non-compliance issues.",
        "Uncapped API Transaction Rates: Traditional models create recurring cost frameworks scaled directly to ongoing employee request loads."
    ]
    for prob in problems:
        p = tf_left.add_paragraph()
        p.text = "• " + prob
        p.font.size = Pt(12)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(10)

    # Right Column Data (The Engineered Resolution)
    right_box = slide2.shapes.add_textbox(Inches(6.8), Inches(2.2), Inches(5.6), Inches(4.5))
    tf_right = right_box.text_frame
    tf_right.word_wrap = True
    p2 = tf_right.paragraphs[0]
    p2.text = "The Technical Vision"
    p2.font.size = Pt(18)
    p2.font.bold = True
    p2.font.color.rgb = ACCENT
    p2.space_after = Pt(14)
    
    solutions = [
        "Autonomous Context Nodes: Running local processing nodes entirely on standard internal workspace computer hardware parameters.",
        "Total Sandbox Isolation: Enforcing strict operational parameters where enterprise assets are never transmitted over external networks.",
        "Predictable Infrastructure Costing: Providing infinite conversational scalability with zero ongoing API message fee constraints."
    ]
    for sol in solutions:
        p = tf_right.add_paragraph()
        p.text = "• " + sol
        p.font.size = Pt(12)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(10)

    # ====================================================================
    # SLIDE 3: TARGET AUDIENCE (Who Is It For?)
    # ====================================================================
    slide3 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide3, "👥 Target Audience Segmentations")
    
    audiences = [
        ("1. Core Corporate Personnel", "Provides instant clarity on leave limits, company values, and policy guidelines, completely eliminating traditional manual file search delays."),
        ("2. HR Operation Teams", "Handles high-frequency, repetitive internal policy lookups automatically, allowing HR managers to focus on complex operational tasks."),
        ("3. Enterprise System Architects", "Establishes a highly secure, privacy-compliant AI template that safely adapts to internal single sign-on security boundaries.")
    ]
    
    box_box = slide3.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_aud = box_box.text_frame
    tf_aud.word_wrap = True
    
    for idx, (title, text) in enumerate(audiences):
        p_title = tf_aud.paragraphs[0] if idx == 0 else tf_aud.add_paragraph()
        p_title.text = title
        p_title.font.size = Pt(16)
        p_title.font.bold = True
        p_title.font.color.rgb = NAVY
        if idx > 0: p_title.space_before = Pt(14)
        
        p_desc = tf_aud.add_paragraph()
        p_desc.text = text
        p_desc.font.size = Pt(12)
        p_desc.font.color.rgb = CHARCOAL
        p_desc.space_before = Pt(4)

    # ====================================================================
    # SLIDE 4: FUNCTIONAL CAPABILITY (What application do)
    # ====================================================================
  # ====================================================================
    # SLIDE 4: FUNCTIONAL CAPABILITY (Cleaned Text Layout)
    # ====================================================================
    slide4 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide4, "🤖 Operational Features & Engine Actions")
    
    feat_box = slide4.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_feat = feat_box.text_frame
    tf_feat.word_wrap = True
    
    features = [
        ("Semantic Intent Recognition", "Evaluates conversational employee queries using context-aware text matching, completely replacing rigid keyword index searches."),
        ("Strict High-Density Summarization", "Configured to extract core policy constraints into clean bullet structures, actively avoiding overwhelming text walls."),
        ("Hard Anti-Hallucination Guardrails", "Enforces a strict corporate validation check. If an option or rule isn't present in the source files, the system declares 'I do not know' rather than fabricating a response."),
        ("Dynamic Profile Personalization", "Captures active local network tokens to match user permissions, ensuring data boundary control.")
    ]
    
    for idx, (title, desc) in enumerate(features):
        p = tf_feat.paragraphs[0] if idx == 0 else tf_feat.add_paragraph()
        p.text = f"🔹 {title}: {desc}" # FIXED: Removed markdown ** symbols
        p.font.size = Pt(13)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(12)
    # ====================================================================
    # SLIDE 5: TECHNICAL DETAILS (Architecture Stack Breakdown)
    # ====================================================================
    slide5 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide5, "⚙️ System Stack & RAG Processing Pipeline")
    
    arch_box = slide5.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_arch = arch_box.text_frame
    tf_arch.word_wrap = True
    
    components = [
        ("User Presentation Layer", "Streamlit open-source Python web framework optimized for high-end corporate styling wrappers."),
        ("Pipeline Orchestration Node", "LangChain framework managing vector retrieval routing and prompt context assembly execution chains."),
        ("Local Embedding Core", "BAAI / bge-small-en-v1.5 high-efficiency vector mapping running locally on system memory blocks."),
        ("Offline Vector Storage Engine", "ChromaDB binary vector array engine running locally via directory database path variables."),
        ("Private Language Inference Processor", "Ollama runtime backend hosting a locally compiled, private, optimized llama3.1 parameter engine.")
    ]
    
    for idx, (title, desc) in enumerate(components):
        p = tf_arch.paragraphs[0] if idx == 0 else tf_arch.add_paragraph()
        p.text = f"▪ **{title}**: {desc}"
        p.font.size = Pt(12.5)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(10)

    # ====================================================================
    # SLIDE 6: HOW THE FOLDER STRUCTURE LOOKS LIKE
    # ====================================================================
    slide6 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide6, "📂 Environment Blueprint & Directory Alignment")
    
    # Text Description
    desc_box = slide6.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(5.0), Inches(4.5))
    tf_d = desc_box.text_frame
    tf_d.word_wrap = True
    p_d = tf_d.paragraphs[0]
    p_d.text = "Predictable System Layout"
    p_d.font.size = Pt(18)
    p_d.font.bold = True
    p_d.font.color.rgb = NAVY
    p_d.space_after = Pt(12)
    
    p_txt = tf_d.add_paragraph()
    p_txt.text = (
        "The runtime landscape is completely transparent and structured. "
        "All database elements, raw corporate assets, pipeline compilers, and user guides "
        "are safely housed inside a single, standard project root path, ensuring simple code maintainability."
    )
    p_txt.font.size = Pt(12)
    p_txt.font.color.rgb = CHARCOAL
    
    # Monospaced Directory Structure Code Box
    tree_box = slide6.shapes.add_textbox(Inches(6.2), Inches(2.2), Inches(6.3), Inches(4.5))
    tf_tree = tree_box.text_frame
    tf_tree.word_wrap = True
    
    tree_lines = [
        "saksoft-copilot/",
        "├── documents/               <-- Raw PDF Assets",
        "├── chroma_db_win/           <-- Database Binaries",
        "├── venv/                    <-- Isolated Core Python Env",
        "├── ingest.py                <-- Chunking & Compiling Engine",
        "├── app.py                   <-- Core Streamlit Dashboard UI",
        "├── generate_guide.py        <-- Automation PDF Generator",
        "└── Saksoft_Copilot_Guide.pdf<-- Live Download Asset"
    ]
    for idx, line in enumerate(tree_lines):
        p = tf_tree.paragraphs[0] if idx == 0 else tf_tree.add_paragraph()
        p.text = line
        p.font.name = 'Courier New'
        p.font.size = Pt(11.5)
        p.font.bold = True if idx == 0 else False
        p.font.color.rgb = NAVY if idx == 0 else CHARCOAL
        p.space_after = Pt(2)

    # ====================================================================
    # SLIDE 7: USER PLAYBOOK (How to talk to Copilot)
    # ====================================================================
    # ====================================================================
    # SLIDE 7: USER PLAYBOOK (Cleaned Text Layout)
    # ====================================================================
    slide7 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide7, "💡 Prompt Engineering Playbook for End-Users")
    
    play_box = slide7.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_play = play_box.text_frame
    tf_play.word_wrap = True
    
    playbook = [
        ("Enforce High Context Specificity", "Broad keyword phrases limit semantic text-matching utility. Users get optimal results by targeting specific policy terms.\nAvoid: 'Tell me about leaves.'\nUse instead: 'What is the annual quota for Earned Leaves, and do they carry over?'"),
        ("Optimize English Phrasing Construction", "The backend matrix matches syntax pathways matching standard English documentation setups.\nAvoid: Mixing multiple languages, regional text strings, or typing queries in colloquial slang.\nUse instead: Direct, grammatically straightforward English sentences."),
        ("Target Structured Output Formats", "The system is explicitly guardrailed to prevent long, overwhelming paragraphs. It handles requests beautifully when explicitly asked for lists.\nAvoid: 'Give me everything on company rules.'\nUse instead: 'Can you list the 5 iCore values with a brief summary of each?'")
    ]
    
    for idx, (title, content) in enumerate(playbook):
        p = tf_play.paragraphs[0] if idx == 0 else tf_play.add_paragraph()
        p.text = f"📌 {title}\n{content}" # FIXED: Removed markdown ** and ❌/✅ symbols that confuse the regex engine
        p.font.size = Pt(12)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(12)
    
    for idx, (title, content) in enumerate(playbook):
        p = tf_play.paragraphs[0] if idx == 0 else tf_play.add_paragraph()
        p.text = f"📌 {title}\n{content}"
        p.font.size = Pt(12)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(12)

    # ====================================================================
    # SLIDE 8: SYSTEM BOUNDARIES & LIMITATIONS
    # ====================================================================
    slide8 = prs.slides.add_slide(blank_layout)
    # Use Crimson themed warning subtitle line
    add_standard_header(slide8, "🔒 System Boundaries & Operational Constraints", "Risk Mitigation & Technical Architecture Disclaimers")
    
    lim_box = slide8.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_lim = lim_box.text_frame
    tf_lim.word_wrap = True
    
    limits = [
        ("Firm Knowledge Cutoff Constraints", "Copilot operates entirely offline to protect data privacy. It cannot execute live queries on the public web and is strictly bound to the PDF files currently inside the local directory folder."),
        ("Administrative Sync Processing Delays", "If HR updates an internal policy manual, the application will not catch the updates automatically. Changes only reflect after the files are saved and the ingestion script is manually compiled."),
        ("Zero Guesswork (Hard Compliance Rules)", "If an option or rule isn't present in the source files, the system will decline to answer. For undocumented edge cases, users are directed to consult HR directly."),
        ("Local Host Resource Hardware Dependencies", "Processing speeds depend on local laptop computing hardware. Heavy background multitasking on the host computer can scale query generation times.")
    ]
    
    for idx, (title, desc) in enumerate(limits):
        p_t = tf_lim.paragraphs[0] if idx == 0 else tf_lim.add_paragraph()
        p_t.text = f"⚠️ {title}"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = CRIMSON
        p_t.space_before = Pt(8)
        
        p_d = tf_lim.add_paragraph()
        p_d.text = desc
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = CHARCOAL

   #====================================================================
    # SLIDE 9: FUTURE ROADMAP & IMPROVISATIONS (FIXED TUPLE UNPACKING)
    # ====================================================================
    slide9 = prs.slides.add_slide(blank_layout)
    add_standard_header(slide9, "🚀 Scalability Roadmap: How Can We Improvise?")
    
    road_box = slide9.shapes.add_textbox(Inches(0.75), Inches(2.2), Inches(11.8), Inches(4.5))
    tf_road = road_box.text_frame
    tf_road.word_wrap = True
    
    roadmap = [
        ("Phase 1: Active Directory Synchronization (Immediate)", "Transitioning from local fallback profile loops to a live Microsoft Graph API Client SDK setup to pull real employee-manager reporting lines directly from MS Teams hierarchy networks on-the-fly."),
        ("Phase 2: Hybrid Cloud Infrastructure Migration", "Deploying private enterprise endpoints via Azure OpenAI (GPT-4o tokens) paired with managed vector repositories like Pinecone or PGVector to seamlessly handle global employee traffic numbers."),
        ("Phase 3: Automated Ingestion Pipeline Triggers", "Connecting an Apache Airflow listener webhook right to our internal corporate SharePoint storage. This automatically re-vectorizes and updates the system whenever an HR admin drops in an updated policy document.")
    ]
    
    for idx, (title, desc) in enumerate(roadmap):
        p = tf_road.paragraphs[0] if idx == 0 else tf_road.add_paragraph()
        p.text = f"🎯 {title}\n{desc}" # ✅ FIXED: Unpacked the tuple into a clean string layout
        p.font.size = Pt(12.5)
        p.font.color.rgb = CHARCOAL
        p.space_after = Pt(14)

    # ====================================================================
    # SLIDE 10: CONCLUSION & DEMO OPENING (Dark Theme Finale)
    # ====================================================================
    slide10 = prs.slides.add_slide(blank_layout)
    apply_solid_background(slide10, NAVY)
    
    end_box = slide10.shapes.add_textbox(Inches(1.0), Inches(2.8), Inches(11.33), Inches(2.0))
    tf_e = end_box.text_frame
    tf_e.word_wrap = True
    
    pe1 = tf_e.paragraphs[0]
    pe1.alignment = PP_ALIGN.CENTER
    pe1.text = "Live Demonstration"
    pe1.font.name = 'Segoe UI'
    pe1.font.size = Pt(44)
    pe1.font.bold = True
    pe1.font.color.rgb = WHITE
    
    pe2 = tf_e.add_paragraph()
    pe2.alignment = PP_ALIGN.CENTER
    pe2.text = "The system is stable and fully operational. Open for Questions."
    pe2.font.name = 'Segoe UI'
    pe2.font.size = Pt(16)
    pe2.font.color.rgb = ACCENT
    pe2.space_before = Pt(10)
    
    # Save Presentation Asset Document
    prs.save(filename)
    print(f"🎉 Executive Slide Deck Compiled Successfully as: '{filename}'")

if __name__ == "__main__":
    create_saksoft_deck()