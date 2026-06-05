import os
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT

def create_copilot_guide_pdf(filename="Saksoft_Copilot_User_Guide.pdf"):
    # 1. Page Setup & Margins (Optimized to fit everything beautifully on 2 clean pages)
    doc = SimpleDocTemplate(
        filename,
        pagesize=letter,
        rightMargin=54,  
        leftMargin=54,
        topMargin=45,
        bottomMargin=45
    )
    
    # 2. Corporate Palette Definitions
    NAVY = colors.HexColor("#0a2540")
    SLATE = colors.HexColor("#475569")
    CHARCOAL = colors.HexColor("#1e293b")
    BORDER_BLUE = colors.HexColor("#107acc")
    CRIMSON = colors.HexColor("#991b1b")
    
    # 3. Custom Styles Setup
    styles = getSampleStyleSheet()
    
    title_style = ParagraphStyle(
        'DocTitle', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=22, leading=26, textColor=NAVY, spaceAfter=2
    )
    
    subtitle_style = ParagraphStyle(
        'DocSubTitle', parent=styles['Normal'],
        fontName='Helvetica', fontSize=11, leading=15, textColor=SLATE, spaceAfter=12
    )
    
    h1_style = ParagraphStyle(
        'SectionH1', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=NAVY,
        spaceBefore=10, spaceAfter=5
    )
    
    limit_h1_style = ParagraphStyle(
        'LimitH1', parent=styles['Normal'],
        fontName='Helvetica-Bold', fontSize=13, leading=17, textColor=CRIMSON,
        spaceBefore=14, spaceAfter=6
    )
    
    body_style = ParagraphStyle(
        'BodyTextCustom', parent=styles['Normal'],
        fontName='Helvetica', fontSize=10, leading=14, textColor=CHARCOAL, spaceAfter=8
    )
    
    # 4. Build Document Flow Structure
    story = []
    
    # Header Banner Elements
    story.append(Paragraph("SAKSOFT COPILOT", title_style))
    story.append(Paragraph("User Onboarding Blueprint & System Boundaries Guide", subtitle_style))
    story.append(HRFlowable(width="100%", thickness=3, color=BORDER_BLUE, spaceBefore=0, spaceAfter=12))
    
    # Intro
    intro_text = (
        "Welcome to your internal HR & Leave Policy Assistant. Saksoft Copilot is built on a private, "
        "fully sandboxed local context engine that cross-references official organizational documentation "
        "to deliver instant, verified summaries. Use this guide to optimize your interactions and understand system boundaries."
    )
    story.append(Paragraph(intro_text, body_style))
    
    # --- SECTION A: PROMPTING STRATEGIES ---
    story.append(HRFlowable(width="100%", thickness=0.5, color=SLATE, spaceBefore=5, spaceAfter=5))
    story.append(Paragraph("💡 Best Practices: How to Structure Your Queries", h1_style))
    
    strategies = [
        ("• Be Specific & Target Keywords", "Broad queries force the engine to evaluate text segments blindly. Providing specific policy names or clear context phrases allows the database to pin down exact paragraphs instantly. <i>(e.g., Use 'What is the carry-over limit for Earned Leaves?' instead of 'Tell me about leaves.')</i>"),
        ("• Maintain English-Language Focus", "The underlying local semantic database maps vector pathways matching standard English linguistic patterns. Avoid mixing regional scripts or complex colloquial slang for optimal matching accuracy."),
        ("• Request Structured Layouts", "The model is specifically guardrailed to prevent long, overwhelming text walls. It performs exceptionally well when explicitly instructed to provide bullet points, numbered breakdowns, or short summaries.")
    ]
    
    for title, desc in strategies:
        story.append(Paragraph(f"<b>{title}</b> — {desc}", body_style))
        
    # --- SECTION B: SYSTEM LIMITATIONS (THE NEW INJECTION) ---
    story.append(Spacer(1, 5))
    story.append(HRFlowable(width="100%", thickness=1, color=CRIMSON, spaceBefore=5, spaceAfter=5))
    story.append(Paragraph("🔒 Known System Boundaries & Constraints", limit_h1_style))
    
    limitations = [
        ("1. Strict Local Knowledge Cutoff", "Copilot operates entirely offline. It does not have live access to the public internet or external search engines. It can <b>only</b> answer questions using the explicit PDF documents currently indexed inside its local database vault."),
        ("2. Real-Time Data Ingestion Delays", "If HR updates a policy or modifies a leave matrix, Copilot will not know about it automatically. Changes only reflect after the file is saved into the source folder and the administrative database ingestion script is manually re-compiled."),
        ("3. Strict Anti-Hallucination Boundaries", "To guarantee total accuracy, the AI is explicitly forbidden from guessing, assuming, or projecting facts. If an answer cannot be explicitly derived from your uploaded files, the system will decline to answer. For undocumented edge cases, please consult HR directly."),
        ("4. Hardware-Bound Processing Speeds", "Because this system runs entirely on local local laptop computing resources to protect data privacy, complex reasoning queries may scale in response time based on your current machine background processing load.")
    ]
    
    for title, desc in limitations:
        story.append(Paragraph(f"<b>{title}</b>", h1_style))
        story.append(Paragraph(desc, body_style))
        story.append(Spacer(1, 2))
        
    # Footer Metadata Anchor
    story.append(Spacer(1, 10))
    story.append(HRFlowable(width="100%", thickness=0.5, color=SLATE, spaceBefore=5, spaceAfter=8))
    
    footer_style = ParagraphStyle('Footer', fontName='Helvetica', fontSize=8, textColor=SLATE, alignment=TA_CENTER)
    story.append(Paragraph("Classification: Internal Use Only | Technology Architecture: Local RAG Node (Offline Secure)", footer_style))
    
    # 5. Compile PDF File Asset
    doc.build(story)
    print(f"🎉 System Success! Updated corporate PDF compiled with limitations as: '{filename}'")

if __name__ == "__main__":
    create_copilot_guide_pdf()