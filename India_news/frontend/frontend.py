import streamlit as st
import requests
from datetime import datetime
import html

# ---------------- CONFIG ----------------
BACKEND_URL = "http://127.0.0.1:5000"

st.set_page_config(
    page_title="NewsWave — Live Headlines",
    page_icon="📰",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

header[data-testid="stHeader"] { background: transparent; }
footer { visibility: hidden; }
#MainMenu { visibility: hidden; }

.stApp {
    font-family: 'Inter', 'Segoe UI', sans-serif;
    background: linear-gradient(135deg, #0f0c29 0%, #302b63 50%, #24243e 100%);
    color: #e4e4e7;
}

/* ── Hero banner ── */
.hero {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero h1 {
    font-size: 2.6rem;
    font-weight: 800;
    background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.3rem;
}
.hero .subtitle {
    color: #a1a1aa;
    font-size: 1rem;
    margin-top: 0;
}
.hero .date-badge {
    display: inline-block;
    margin-top: 0.6rem;
    padding: 5px 16px;
    border-radius: 999px;
    background: rgba(139, 92, 246, 0.15);
    border: 1px solid rgba(139, 92, 246, 0.3);
    color: #c4b5fd;
    font-size: 0.85rem;
    font-weight: 500;
}

/* ── Scope toggle pills ── */
.scope-row {
    display: flex;
    justify-content: center;
    gap: 12px;
    margin: 1.2rem 0;
}

/* ── Streamlit radio as pills override ── */
div[role="radiogroup"] {
    display: flex !important;
    justify-content: center;
    gap: 10px;
}
div[role="radiogroup"] label {
    background: rgba(255,255,255,0.06) !important;
    border: 1px solid rgba(255,255,255,0.12) !important;
    border-radius: 999px !important;
    padding: 8px 22px !important;
    color: #d4d4d8 !important;
    font-weight: 500 !important;
    cursor: pointer;
    transition: all 0.2s;
}
div[role="radiogroup"] label[data-checked="true"],
div[role="radiogroup"] label:has(input:checked) {
    background: linear-gradient(135deg, #7c3aed, #6366f1) !important;
    border-color: #8b5cf6 !important;
    color: #fff !important;
}
div[role="radiogroup"] label p { margin: 0 !important; }

/* ── Category chips ── */
.cat-chips {
    display: flex;
    justify-content: center;
    flex-wrap: wrap;
    gap: 10px;
    margin-bottom: 1rem;
}

/* ── Selectbox styling ── */
div[data-baseweb="select"] {
    max-width: 260px;
    margin: 0 auto;
}
div[data-baseweb="select"] > div {
    background: rgba(255,255,255,0.07) !important;
    border: 1px solid rgba(255,255,255,0.15) !important;
    border-radius: 12px !important;
    color: #e4e4e7 !important;
}

/* ── Fetch button ── */
.stButton > button {
    background: linear-gradient(135deg, #7c3aed, #6366f1);
    color: #fff;
    font-size: 15px;
    font-weight: 600;
    padding: 10px 32px;
    border-radius: 12px;
    border: none;
    transition: transform 0.15s, box-shadow 0.2s;
    box-shadow: 0 4px 20px rgba(99, 102, 241, 0.35);
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 28px rgba(99, 102, 241, 0.5);
    background: linear-gradient(135deg, #6d28d9, #4f46e5);
}
.stButton > button:active { transform: translateY(0); }

/* ── News cards ── */
.news-card {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border: 1px solid rgba(255, 255, 255, 0.08);
    padding: 18px 22px;
    border-radius: 16px;
    margin-bottom: 14px;
    display: flex;
    align-items: flex-start;
    gap: 14px;
    transition: transform 0.2s, border-color 0.2s, box-shadow 0.2s;
}
.news-card:hover {
    transform: translateY(-3px);
    border-color: rgba(139, 92, 246, 0.4);
    box-shadow: 0 8px 30px rgba(139, 92, 246, 0.12);
}
.news-num {
    flex-shrink: 0;
    width: 36px;
    height: 36px;
    background: linear-gradient(135deg, #7c3aed, #6366f1);
    color: #fff;
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-weight: 700;
    font-size: 0.95rem;
}
.news-card a {
    color: #e4e4e7;
    text-decoration: none;
    font-weight: 500;
    font-size: 1.05rem;
    line-height: 1.5;
    transition: color 0.15s;
}
.news-card a:hover { color: #a78bfa; }

/* ── Section header ── */
.section-title {
    text-align: center;
    font-size: 1.3rem;
    font-weight: 700;
    color: #c4b5fd;
    margin: 1.5rem 0 1rem;
}

/* ── Audio bar ── */
.audio-bar {
    display: flex;
    justify-content: center;
    gap: 14px;
    margin: 1.5rem 0;
    padding: 14px;
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 16px;
    max-width: 400px;
    margin-left: auto;
    margin-right: auto;
}

/* ── Updated badge ── */
.updated-badge {
    text-align: center;
    color: #71717a;
    font-size: 0.82rem;
    margin-top: 0.5rem;
}

/* ── Divider ── */
.glass-divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(139,92,246,0.3), transparent);
    margin: 1rem 0;
}

/* hide default label for selectbox */
.stSelectbox label { color: #a1a1aa !important; font-weight: 500 !important; }
</style>
""", unsafe_allow_html=True)

# ---------------- HERO ----------------
st.markdown(f"""
<div class="hero">
    <h1>📰 NewsWave</h1>
    <p class="subtitle">Real-time headlines from India &amp; the world — listen or read.</p>
    <span class="date-badge">🗓 {datetime.now().strftime('%A, %d %B %Y')}</span>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="glass-divider"></div>', unsafe_allow_html=True)

# ---------------- SESSION STATE ----------------
if "news_data" not in st.session_state:
    st.session_state.news_data = []
if "news_text" not in st.session_state:
    st.session_state.news_text = ""
if "last_updated" not in st.session_state:
    st.session_state.last_updated = ""

# ---------------- CONTROLS ----------------
col_left, col_mid, col_right = st.columns([1, 2, 1])

with col_mid:
    scope = st.radio("Scope", ["🇮🇳 National", "🌍 International"], horizontal=True, label_visibility="collapsed")
    scope_value = "national" if "National" in scope else "international"

    category = st.selectbox(
        "Category",
        ["General", "Sports", "Entertainment", "Health", "Business", "Technology"],
    )

    st.markdown("")  # spacer
    fetch_col1, fetch_col2, fetch_col3 = st.columns([1, 2, 1])
    with fetch_col2:
        fetch_clicked = st.button("⚡ Fetch Headlines", use_container_width=True)

# ---------------- FETCH NEWS ----------------
if fetch_clicked:
    try:
        response = requests.get(
            f"{BACKEND_URL}/news",
            params={"scope": scope_value, "category": category.lower()},
            timeout=10
        )
        st.session_state.news_data = response.json()
        st.session_state.news_text = " ".join([item["title"] for item in st.session_state.news_data])
        st.session_state.last_updated = datetime.now().strftime("%d %b %Y, %I:%M %p")
    except requests.exceptions.RequestException as e:
        st.error(f"Backend error: {e}")

st.markdown('<div class="glass-divider"></div>', unsafe_allow_html=True)

# ---------------- DISPLAY HEADLINES ----------------
if st.session_state.news_data:
    st.markdown(
        f'<div class="section-title">Top {html.escape(category)} Headlines — {html.escape(scope)}</div>',
        unsafe_allow_html=True
    )

    for i, item in enumerate(st.session_state.news_data, 1):
        escaped_title = html.escape(item["title"])
        escaped_link = html.escape(item["link"])
        st.markdown(
            f"""
            <div class="news-card">
                <div class="news-num">{i}</div>
                <div><a href="{escaped_link}" target="_blank" rel="noopener noreferrer">{escaped_title}</a></div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown(f'<div class="updated-badge">🕒 Last updated: {html.escape(st.session_state.last_updated)}</div>', unsafe_allow_html=True)

    # ── Audio controls ──
    st.markdown('<div class="glass-divider"></div>', unsafe_allow_html=True)

    audio_l, audio_c, audio_r = st.columns([1, 2, 1])
    with audio_c:
        play_col, stop_col = st.columns(2)
        with play_col:
            if st.button("▶️  Listen", use_container_width=True):
                if st.session_state.news_text:
                    safe_text = st.session_state.news_text.replace("\\", "\\\\").replace("`", "\\`").replace("$", "\\$")
                    st.components.v1.html(
                        f"""
                        <script>
                            speechSynthesis.cancel();
                            const utterance = new SpeechSynthesisUtterance(`{safe_text}`);
                            utterance.lang = 'en-IN';
                            speechSynthesis.speak(utterance);
                        </script>
                        """,
                        height=0
                    )
                else:
                    st.warning("Fetch news first!")
        with stop_col:
            if st.button("⏹  Stop", use_container_width=True):
                st.components.v1.html(
                    """
                    <script>
                        speechSynthesis.cancel();
                    </script>
                    """,
                    height=0
                )
else:
    st.markdown("""
    <div style="text-align:center; padding:3rem 1rem; color:#71717a;">
        <p style="font-size:2.5rem; margin-bottom:0.5rem;">🎧</p>
        <p style="font-size:1.1rem;">Select a scope &amp; category above, then hit <b>Fetch Headlines</b></p>
    </div>
    """, unsafe_allow_html=True)
