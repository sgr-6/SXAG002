"""
╔══════════════════════════════════════════════════════════════╗
║                    AURAX SOLUTIONS                          ║
║          AI LEGAL DOCUMENT AGENT (CLOUD EDITION)            ║
╚══════════════════════════════════════════════════════════════╝
"""

import streamlit as st
import google.generativeai as genai
from pypdf import PdfReader
import io
import urllib.parse
from deep_translator import GoogleTranslator
import os

# ─────────────────────────────────────────────
#  PAGE CONFIG & CSS
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="AuraX solutions",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=DM+Sans:wght@300;400;500&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
    --navy:   #0a0f1e;
    --navy2:  #111827;
    --gold:   #c9a84c;
    --gold2:  #e8c96b;
    --slate:  #94a3b8;
    --white:  #f1f5f9;
    --card:   rgba(255,255,255,0.04);
    --border: rgba(201,168,76,0.25);
}

html, body, [data-testid="stAppViewContainer"], p, li, span, div { 
    font-size: 20px !important; 
    background: var(--navy); 
    color: var(--white); 
    font-family: 'DM Sans', sans-serif; 
}

[data-testid="stSidebar"] { background: var(--navy2) !important; border-right: 1px solid var(--border); }
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }

[data-testid="stSidebar"], [data-testid="stSidebar"][aria-expanded="false"], [data-testid="stSidebar"][aria-expanded="true"] {
    transform: translateX(0) !important; min-width: 280px !important; width: 280px !important;
    display: block !important; visibility: visible !important; opacity: 1 !important; position: relative !important; left: 0 !important;
}
[data-testid="collapsedControl"], button[kind="header"], [data-testid="stSidebarCollapseButton"] { display: none !important; }
section[data-testid="stSidebarContent"] { display: block !important; visibility: visible !important; }

.hero { text-align: center; padding: 1.5rem 1rem 1.5rem; border-bottom: 1px solid var(--border); margin-bottom: 2rem; }
.hero-badge { display: inline-block; font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; letter-spacing: 0.2em; text-transform: uppercase; color: var(--gold); border: 1px solid var(--border); padding: 0.35rem 1rem; border-radius: 999px; margin-bottom: 0.9rem; background: rgba(201,168,76,0.07); }
.hero-title { font-family: 'Playfair Display', serif; font-size: clamp(2.5rem, 5vw, 4rem); font-weight: 700; background: linear-gradient(135deg, var(--gold2) 0%, #fff 60%, var(--gold) 100%); -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text; margin: 0 0 0.4rem; line-height: 1.15; }
.hero-sub { color: var(--slate); font-size: 1.2rem; font-weight: 300; letter-spacing: 0.04em; }

.section-label { font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; letter-spacing: 0.18em; text-transform: uppercase; color: var(--gold); margin-bottom: 0.5rem; }
.section-title { font-family: 'Playfair Display', serif; font-size: 1.8rem; color: var(--white); margin: 0 0 1.2rem; }
.card { background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 1.4rem 1.6rem; margin-bottom: 1.2rem; backdrop-filter: blur(6px); }

.pill { font-family: 'JetBrains Mono', monospace; font-size: 0.85rem; letter-spacing: 0.1em; padding: 0.3rem 0.8rem; border-radius: 999px; font-weight: 600; }
.pill-red    { background: rgba(239,68,68,0.15);  color: #fca5a5; border: 1px solid rgba(239,68,68,0.4);  }
.pill-amber  { background: rgba(245,158,11,0.15); color: #fcd34d; border: 1px solid rgba(245,158,11,0.4); }
.pill-green  { background: rgba(34,197,94,0.12);  color: #86efac; border: 1px solid rgba(34,197,94,0.35); }

.chat-bubble-user { background: rgba(201,168,76,0.12); border: 1px solid rgba(201,168,76,0.3); border-radius: 12px 12px 2px 12px; padding: 1rem 1.3rem; margin: 0.6rem 0 0.6rem 3rem; font-size: 1.15rem !important; color: var(--white); }
.chat-bubble-ai { background: rgba(255,255,255,0.04); border: 1px solid rgba(255,255,255,0.1); border-radius: 12px 12px 12px 2px; padding: 1rem 1.3rem; margin: 0.6rem 3rem 0.6rem 0; font-size: 1.15rem !important; color: var(--white); line-height: 1.65; }
.chat-label { font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; letter-spacing: 0.15em; text-transform: uppercase; color: var(--slate); margin-bottom: 0.3rem; }

[data-testid="stTextInput"] input, [data-testid="stTextArea"] textarea { 
    background: #0a0f1e !important; 
    border: 1px solid var(--gold) !important; 
    color: #f1f5f9 !important; 
    border-radius: 8px !important; 
    font-family: 'DM Sans', sans-serif !important; 
    font-size: 1.15rem !important;
}

/* ── FILE UPLOADER FIX ── */
[data-testid="stFileUploader"] section { 
    background-color: #0a0f1e !important; 
    border: 1px dashed var(--gold) !important; 
    border-radius: 10px !important; 
}
[data-testid="stFileUploader"] button {
    background: #111827 !important;
    color: #c9a84c !important;
    border: 1px solid #c9a84c !important;
}
[data-testid="stFileUploader"] div, [data-testid="stFileUploader"] span, [data-testid="stFileUploader"] small {
    color: #94a3b8 !important;
}

.stButton > button { background: linear-gradient(135deg, var(--gold) 0%, var(--gold2) 100%) !important; color: #0a0f1e !important; font-family: 'JetBrains Mono', monospace !important; font-weight: 600 !important; letter-spacing: 0.08em !important; border: none !important; border-radius: 8px !important; font-size: 1rem !important; padding: 0.6rem 1rem !important; }
.stButton > button:hover { opacity: 0.88 !important; transform: translateY(-1px) !important; }
.gold-divider { height: 1px; background: linear-gradient(90deg, transparent, var(--gold), transparent); margin: 2rem 0; border: none; }
.status-chip { display: inline-flex; align-items: center; gap: 0.4rem; font-family: 'JetBrains Mono', monospace; font-size: 0.75rem; letter-spacing: 0.1em; color: #86efac; background: rgba(34,197,94,0.1); border: 1px solid rgba(34,197,94,0.3); padding: 0.3rem 0.85rem; border-radius: 999px; }
.stSpinner > div { border-top-color: var(--gold) !important; }

.gmail-btn {
    display: inline-block;
    background: #ea4335;
    color: #ffffff !important;
    padding: 0.7rem 1.2rem;
    border-radius: 8px;
    text-decoration: none;
    font-family: 'JetBrains Mono', monospace;
    font-weight: 600;
    font-size: 0.9rem;
    margin-top: 0.5rem;
    border: 1px solid #c5221f;
    transition: opacity 0.2s;
}
.gmail-btn:hover { opacity: 0.85; }
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SESSION STATE & MAPS
# ─────────────────────────────────────────────
LANG_CODES = {
    "English": "en",
    "Kannada (ಕನ್ನಡ)": "kn",
    "Hindi (हिंदी)": "hi",
    "Tamil (தமிழ்)": "ta",
    "Telugu (తెలుగు)": "te"
}

def init_state():
    defaults = {
        "doc_text": None,
        "doc_name": None,
        "analysis_done": False,
        "analysis_result": None,
        "chat_history": [],
        "email_draft": None,
        "language_name": "English",
        "api_key_valid": False
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

init_state()

def extract_pdf_text(uploaded_file) -> str:
    try:
        pdf_bytes = uploaded_file.read()
        reader = PdfReader(io.BytesIO(pdf_bytes))
        pages_text = [p.extract_text().strip() for p in reader.pages if p.extract_text()]
        return "\n\n".join(pages_text)
    except Exception as e:
        raise RuntimeError(f"PDF extraction failed: {e}")

# ─────────────────────────────────────────────
#  TRANSLATION HELPER
# ─────────────────────────────────────────────
def translate_text(text: str, target_lang: str) -> str:
    if not text or target_lang == "en" or "NONE FOUND" in text.upper():
        return text
    try:
        return GoogleTranslator(source='en', target=target_lang).translate(text)
    except Exception as e:
        return text + f"\n\n*(Translation failed. Check Wi-Fi)*"

# ─────────────────────────────────────────────
#  GEMINI AI CONFIGURATION
# ─────────────────────────────────────────────
def get_gemini_model():
    return genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        generation_config=genai.GenerationConfig(temperature=0.3, max_output_tokens=4096),
        system_instruction="You are LexAI, an expert AI legal analyst created by AuraX. Always be clear and proactive."
    )

ANALYSIS_PROMPT_TEMPLATE = """
You are analyzing a legal document. Provide a thorough analysis using EXACTLY the structure below. Use the delimiter markers. 
Respond in ENGLISH.

===DOCUMENT===
{doc_text}
===END DOCUMENT===

Respond with EXACTLY this structure:

===SUMMARY===
Write 3-5 sentences explaining what this document is and who the parties are. 
===END SUMMARY===

===RED_FLAGS===
List every dangerous or one-sided clause. Format:
• [CLAUSE]: Explanation.
If none, write: NONE FOUND
===END RED_FLAGS===

===OBLIGATIONS===
List every key obligation/deadline. Format:
• [OBLIGATION]: What user must do.
If none, write: NONE FOUND
===END OBLIGATIONS===

===SAFE_TERMS===
List standard, fair, protective clauses. Format:
• [CLAUSE]: Why it is positive.
If none, write: NONE FOUND
===END SAFE_TERMS===

===NEXT_STEPS===
Give 4-6 actionable steps the user should take. Number each step.
===END NEXT_STEPS===
"""

def run_initial_analysis(doc_text: str, target_lang: str, api_key: str) -> dict:
    genai.configure(api_key=api_key)
    model = get_gemini_model()
    
    truncated = doc_text[:25_000]
    prompt = ANALYSIS_PROMPT_TEMPLATE.format(doc_text=truncated)
    
    try:
        response = model.generate_content(prompt)
        raw = response.text
    except Exception as e:
        raise RuntimeError(f"Gemini API call failed: {e}")

    def extract_section(text, tag):
        try:
            start = text.index(f"==={tag}===") + len(f"==={tag}===")
            end   = text.index(f"===END {tag}===")
            content = text[start:end].strip()
            return translate_text(content, target_lang)
        except ValueError:
            return f"Could not parse {tag} section."

    return {
        "summary":     extract_section(raw, "SUMMARY"),
        "red_flags":   extract_section(raw, "RED_FLAGS"),
        "obligations": extract_section(raw, "OBLIGATIONS"),
        "safe_terms":  extract_section(raw, "SAFE_TERMS"),
        "next_steps":  extract_section(raw, "NEXT_STEPS"),
    }

def ask_question(question: str, doc_text: str, chat_history: list, target_lang: str, api_key: str) -> str:
    genai.configure(api_key=api_key)
    english_q = translate_text(question, "en") if target_lang != "en" else question

    model = genai.GenerativeModel(
        model_name="gemini-2.0-flash",
        generation_config=genai.GenerationConfig(temperature=0.4, max_output_tokens=1024),
        system_instruction="You are LexAI, a legal document assistant. Answer based ONLY on the provided document. Respond in ENGLISH."
    )
    
    history_text = ""
    for turn in chat_history[-6:]:
        role = "User" if turn["role"] == "user" else "LexAI"
        history_text += f"{role}: {turn.get('english_content', turn['content'])}\n"

    full_prompt = f"LEGAL DOCUMENT:\n{doc_text[:20_000]}\n\nCONVERSATION HISTORY:\n{history_text}\n\nCURRENT QUESTION:\n{english_q}\n\nAnswer based on the document above."

    try:
        response = model.generate_content(full_prompt)
        english_ans = response.text.strip()
        final_ans = translate_text(english_ans, target_lang)
        return final_ans, english_q, english_ans
    except Exception as e:
        return f"⚠️ Error getting response: {e}", "", ""

def generate_pushback_email(red_flags: str, target_lang: str, api_key: str) -> str:
    genai.configure(api_key=api_key)
    model = get_gemini_model()
    prompt = f"Write a polite but firm, professional email in English to negotiate these red flags found in a contract.\nRED FLAGS: {red_flags}"
    try:
        response = model.generate_content(prompt)
        english_email = response.text.strip()
        return translate_text(english_email, target_lang)
    except Exception:
        return "⚠️ Error generating email."

def create_gmail_link(email_body: str) -> str:
    base_url = "https://mail.google.com/mail/?view=cm&fs=1&tf=1"
    subject = urllib.parse.quote("Contract Negotiation Request")
    body = urllib.parse.quote(email_body)
    return f"{base_url}&su={subject}&body={body}"

# ─────────────────────────────────────────────
#  UI RENDERERS
# ─────────────────────────────────────────────
def render_risk_section(analysis: dict, target_lang: str, api_key: str):
    st.markdown('<div style="margin-bottom:0.5rem"><span class="pill pill-red">🔴 HIGH RISK — Dangerous Clauses</span></div>', unsafe_allow_html=True)
    if "NONE FOUND" in analysis["red_flags"].strip().upper(): 
        st.success("✅ No dangerous clauses detected.")
    else: 
        st.error(analysis["red_flags"])
        st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)
        if st.button("✉️ Draft Pushback Email"):
            with st.spinner("Drafting email..."):
                st.session_state.email_draft = generate_pushback_email(analysis["red_flags"], target_lang, api_key)
                
        if st.session_state.email_draft:
            st.markdown("##### 📝 Generated Negotiation Email")
            st.text_area("Review your email:", st.session_state.email_draft, height=250)
            gmail_url = create_gmail_link(st.session_state.email_draft)
            st.markdown(f'<a href="{gmail_url}" target="_blank" class="gmail-btn">✉️ Open in Gmail Web</a>', unsafe_allow_html=True)
            
    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    
    st.markdown('<div style="margin-bottom:0.5rem"><span class="pill pill-amber">🟡 OBLIGATIONS — Your Responsibilities</span></div>', unsafe_allow_html=True)
    if "NONE FOUND" in analysis["obligations"].strip().upper(): st.info("ℹ️ No specific obligations identified.")
    else: st.warning(analysis["obligations"])

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    
    st.markdown('<div style="margin-bottom:0.5rem"><span class="pill pill-green">🟢 SAFE TERMS — Protections for You</span></div>', unsafe_allow_html=True)
    if "NONE FOUND" in analysis["safe_terms"].strip().upper(): st.info("ℹ️ No specific protective clauses identified.")
    else: st.success(analysis["safe_terms"])


# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div class="sidebar-logo">⚖️ AuraX solutions</div>
    <div class="sidebar-tagline">AI Legal Action Agent</div>
    """, unsafe_allow_html=True)

    # ── API KEY INPUT ──
    st.markdown("### 🔑 API Key")
    user_api_key = st.text_input("Enter Google Gemini API Key", type="password")
    
    if user_api_key:
        st.session_state.api_key_valid = True
    else:
        st.session_state.api_key_valid = False
        st.warning("Please enter your API Key to proceed.")

    st.divider()

    st.markdown("### 🌐 Setup")
    selected_lang_name = st.selectbox(
        "Choose Language", 
        list(LANG_CODES.keys()),
        index=list(LANG_CODES.keys()).index(st.session_state.language_name)
    )
    
    target_lang_code = LANG_CODES[selected_lang_name]

    if selected_lang_name != st.session_state.language_name:
        st.session_state.language_name = selected_lang_name
        if st.session_state.doc_text:
            st.session_state.analysis_done = False
            st.rerun()

    if st.session_state.doc_text:
        st.divider()
        st.markdown("### 📄 Document")
        st.markdown(f"**{st.session_state.doc_name}**\n- {len(st.session_state.doc_text.split()):,} words", unsafe_allow_html=True)

        if st.button("🗑️ Clear Document"):
            for key in ["doc_text","doc_name","analysis_done","analysis_result","chat_history","email_draft"]:
                st.session_state[key] = None if "result" in key or "text" in key or "name" in key or "draft" in key else (False if "done" in key else [])
            st.rerun()

# ─────────────────────────────────────────────
#  MAIN UI / HERO HEADER
# ─────────────────────────────────────────────

col1, col2, col3 = st.columns([2, 1.5, 2])
with col2:
    if os.path.exists("IMG-20260329-WA0015.jpg.jpeg"):
        st.image("IMG-20260329-WA0015.jpg.jpeg", use_container_width=True)

st.markdown("""
<div class="hero">
    <div class="hero-badge">✦ CLOUD EDITION ✦</div>
    <h1 class="hero-title">AuraX solutions</h1>
    <p class="hero-sub">Upload any legal document · Powered by Gemini Flash</p>
</div>
""", unsafe_allow_html=True)

if not st.session_state.api_key_valid:
    st.error("🛑 Please enter your Google Gemini API Key in the sidebar to start.")
    st.stop()

st.markdown('<div class="section-label">STEP 01</div>', unsafe_allow_html=True)
st.markdown('<div class="section-title">Upload Your Legal Document</div>', unsafe_allow_html=True)

uploaded_file = st.file_uploader("Drop a PDF here", type=["pdf"], label_visibility="collapsed")

if uploaded_file is not None:
    if uploaded_file.name != st.session_state.doc_name:
        with st.spinner("📄 Extracting text..."):
            try:
                st.session_state.doc_text   = extract_pdf_text(uploaded_file)
                st.session_state.doc_name   = uploaded_file.name
                st.session_state.analysis_done   = False
                st.session_state.analysis_result = None
                st.session_state.chat_history    = []
                st.session_state.email_draft     = None
                st.rerun()
            except RuntimeError as e:
                st.error(f"❌ {e}")
                st.stop()

if st.session_state.doc_text and not st.session_state.analysis_done:
    st.markdown("<hr class='gold-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">STEP 02 — AUTO-ANALYSIS</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">AI Document Analysis</div>', unsafe_allow_html=True)

    with st.spinner(f"🧠 AI is analyzing and translating..."):
        try:
            st.session_state.analysis_result = run_initial_analysis(st.session_state.doc_text, target_lang_code, user_api_key)
            st.session_state.analysis_done   = True
            st.rerun()
        except RuntimeError as e:
            st.error(f"❌ Analysis failed: {e}")
            st.stop()

if st.session_state.analysis_done and st.session_state.analysis_result:
    result = st.session_state.analysis_result

    st.markdown('<div class="card"><div class="section-label" style="margin-bottom:0.4rem">📝 PLAIN-ENGLISH SUMMARY</div>', unsafe_allow_html=True)
    st.markdown(result["summary"])
    st.markdown("</div>", unsafe_allow_html=True)

    st.markdown('<div class="section-label" style="margin-top:1.5rem">🚦 TRAFFIC LIGHT RISK ASSESSMENT</div>', unsafe_allow_html=True)
    render_risk_section(result, target_lang_code, user_api_key)

    st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)
    st.markdown('<div class="card"><div class="section-label" style="margin-bottom:0.4rem">🎯 PROACTIVE NEXT STEPS</div>', unsafe_allow_html=True)
    st.markdown(result["next_steps"])
    st.markdown("</div>", unsafe_allow_html=True)

if st.session_state.doc_text:
    st.markdown("<hr class='gold-divider'>", unsafe_allow_html=True)
    st.markdown('<div class="section-label">STEP 03 — INTERACTIVE Q&A</div>', unsafe_allow_html=True)
    st.markdown('<div class="section-title">Ask Anything About This Document</div>', unsafe_allow_html=True)

    chat_container = st.container()
    with chat_container:
        if not st.session_state.chat_history:
             st.markdown("""<div class="card" style="text-align:center; color:var(--slate); padding:1.5rem;"><div style="font-size:1.6rem; margin-bottom:0.5rem">💬</div>Ask me anything about your document.</div>""", unsafe_allow_html=True)
        else:
            for turn in st.session_state.chat_history:
                if turn["role"] == "user":
                    st.markdown(f'<div><div class="chat-label" style="text-align:right; margin-right:0.2rem">YOU</div><div class="chat-bubble-user">{turn["content"]}</div></div>', unsafe_allow_html=True)
                else:
                    st.markdown(f'<div><div class="chat-label">AURA AI</div><div class="chat-bubble-ai">{turn["content"]}</div></div>', unsafe_allow_html=True)

    simplify_mode = st.toggle("🧒 'Explain Like I'm 5' Mode")

    col_input, col_btn = st.columns([5, 1])
    with col_input:
        user_question = st.text_input("Ask a question", placeholder="Type your question...", label_visibility="collapsed", key="qa_input")
    with col_btn:
        send_clicked = st.button("ASK →", use_container_width=True)

    if st.session_state.chat_history:
        if st.button("🗑️ Clear Chat", key="clear_chat"):
            st.session_state.chat_history = []
            st.rerun()

    if send_clicked and user_question.strip():
        final_question = user_question.strip()
        if simplify_mode: final_question += " (Explain very simply using analogies, as if I am 5 years old.)"

        with st.spinner("🧠 Translating & Generating Answer..."):
            ai_ans, eng_q, eng_a = ask_question(final_question, st.session_state.doc_text, st.session_state.chat_history, target_lang_code, user_api_key)
            
        st.session_state.chat_history.append({"role": "user", "content": user_question.strip(), "english_content": eng_q})
        st.session_state.chat_history.append({"role": "ai", "content": ai_ans, "english_content": eng_a})
        st.rerun()

st.markdown("<div style='height:3rem'></div>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; border-top: 1px solid rgba(201,168,76,0.2); padding-top: 1.5rem; color: rgba(148,163,184,0.6); font-family: 'JetBrains Mono', monospace; font-size: 0.8rem; letter-spacing: 0.12em;">
    AURAX SOLUTIONS · CLOUD AI AGENT
</div>
""", unsafe_allow_html=True)