import streamlit as st

from lib.auth import do_logout


CSS = """
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">

<style>
:root {
  --tg-navy:        #F7F8FC;
  --tg-navy-2:      #FFFFFF;
  --tg-navy-3:      #F0F2F8;
  --tg-navy-4:      #E8EAF2;
  --tg-card:        #FFFFFF;
  --tg-card-2:      #F8F9FC;
  --tg-gold:        #C8871A;
  --tg-gold-2:      #D4972E;
  --tg-gold-dim:    rgba(200,135,26,0.10);
  --tg-border:      rgba(200,135,26,0.22);
  --tg-border-soft: rgba(0,0,0,0.08);
  --tg-ink:         #1A1D2E;
  --tg-ink-2:       #3D4155;
  --tg-muted:       #8B90A5;
  --tg-success:     #16A34A;
  --tg-danger:      #DC2626;
  --tg-warning:     #D97706;
  --tg-info:        #2563EB;
  --tg-glow:        0 0 0 3px rgba(200,135,26,0.14);
  --tg-shadow:      0 1px 3px rgba(0,0,0,0.06), 0 4px 16px rgba(0,0,0,0.04);
}

html, body, [class*="css"], .stApp, .stMarkdown {
    font-family: 'Space Grotesk', Arial, sans-serif !important;
    color: var(--tg-ink);
}
.stApp { background: var(--tg-navy) !important; }

#MainMenu, footer, header[data-testid="stHeader"] { display:none !important; height:0 !important; }
[data-testid="stSidebarNav"], [data-testid="stSidebar"] { display: none !important; }
[data-testid="stToolbar"] { display: none !important; }
.block-container { padding: 0.6rem 1.5rem 1.4rem 1.5rem !important; max-width: 1500px; }

/* Lock the whole page to the viewport — only inner panels scroll */
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stMain"] {
    height: 100vh !important;
    max-height: 100vh !important;
    overflow: hidden !important;
}
[data-testid="stMainBlockContainer"], .block-container {
    height: 100vh !important;
    max-height: 100vh !important;
    overflow: hidden !important;
}
/* Right column on dashboard scrolls if cards exceed viewport */
.st-key-top_patterns_scroll {
    max-height: calc(100vh - 170px);
    overflow-y: auto; overflow-x: hidden;
    padding-right: 4px;
}
.st-key-top_patterns_scroll::-webkit-scrollbar { width: 6px; }
.st-key-top_patterns_scroll::-webkit-scrollbar-thumb { background: var(--tg-border); border-radius: 4px; }
.st-key-top_patterns_scroll::-webkit-scrollbar-track { background: transparent; }

/* ======================= TOP APP BAR ======================= */
.app-bar-row {
    background: #FFFFFF;
    border-bottom: 1px solid var(--tg-border-soft);
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    margin: -0.6rem -1.5rem 14px -1.5rem;
    padding: 10px 22px;
}
.app-bar-title {
    display:flex; align-items:center; gap:10px;
    font-size: 14.5px; font-weight:700; color:var(--tg-ink); letter-spacing:0.04em;
    height: 38px; line-height: 38px;
}
.app-bar-title > span { display:flex; align-items:center; height: 38px; }
.app-bar-title .brand-mark {
    width: 30px; height: 30px; border-radius: 7px;
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%);
    display:inline-flex; align-items:center; justify-content:center;
    font-size: 16px; box-shadow: 0 2px 6px rgba(200,135,26,0.25);
    flex-shrink: 0;
}
.app-bar-title .title-pill {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%);
    color: #fff; padding: 4px 10px; border-radius: 6px; font-size: 10.5px;
    letter-spacing: 0.08em; font-family: 'JetBrains Mono', monospace;
    box-shadow: 0 1px 4px rgba(200,135,26,0.25);
    height: 22px; line-height: 1;
    display:inline-flex; align-items:center;
}
.app-bar-user {
    display:flex; align-items:center; justify-content:flex-end; gap:10px;
    color: var(--tg-ink-2); font-size: 13px; height: 38px;
}
.app-bar-user .user-chip {
    background: var(--tg-gold-dim); padding:7px 14px; border-radius:18px;
    color: var(--tg-gold); font-weight:600; border:1px solid var(--tg-border);
    display:inline-flex; align-items:center; gap:6px; height: 38px; box-sizing: border-box;
    font-size: 12.5px;
}
/* Navbar container */
.st-key-navbar {
    background: #FFFFFF;
    border-bottom: 1px solid var(--tg-border-soft);
    box-shadow: 0 1px 3px rgba(0,0,0,0.04);
    margin: -0.6rem -1.5rem 14px -1.5rem;
    padding: 10px 22px 10px 22px;
}
/* All navbar columns center their contents vertically */
.st-key-navbar [data-testid="stHorizontalBlock"] { align-items: center !important; }
/* Strip default markdown margin so the title text sits at the same baseline as buttons */
.st-key-navbar .stMarkdown,
.st-key-navbar [data-testid="stMarkdownContainer"],
.st-key-navbar [data-testid="stMarkdownContainer"] > * {
    margin: 0 !important;
    padding: 0 !important;
    line-height: 1 !important;
}

/* Pill-tab nav buttons (Dashboard / Patterns / Accounts) */
.st-key-navbar .stButton > button {
    background: transparent !important;
    border: 1px solid transparent !important;
    border-radius: 8px !important;
    color: var(--tg-ink-2) !important;
    padding: 8px 14px !important;
    font-size: 13.5px !important;
    font-weight: 600 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    height: 38px !important;
    line-height: 1 !important;
    letter-spacing: 0.02em !important;
    box-shadow: none !important;
    margin: 0 !important;
    transition: color .15s, background .15s, border-color .15s !important;
}
.st-key-navbar .stButton > button:hover {
    background: rgba(200,135,26,0.08) !important;
    color: var(--tg-gold) !important;
    border-color: rgba(200,135,26,0.25) !important;
    transform: none !important;
}
/* Active tab — gold tint + gold border + gold text */
.st-key-navbar_home_active button,
.st-key-navbar_patterns_active button,
.st-key-navbar_accounts_active button {
    color: var(--tg-gold) !important;
    background: rgba(200,135,26,0.10) !important;
    border-color: var(--tg-gold) !important;
}
/* Logout — gold gradient pill, same height as tabs */
.st-key-navbar_logout button {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
    color:#fff !important;
    border: 1px solid var(--tg-gold) !important;
    border-radius: 8px !important;
    padding: 8px 14px !important;
    height: 38px !important;
    margin: 0 !important;
    font-size: 13px !important;
    box-shadow: 0 2px 8px rgba(200,135,26,0.25) !important;
}
.st-key-navbar_logout button:hover {
    filter: brightness(1.08);
    color:#fff !important;
    border-color: var(--tg-gold) !important;
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
}

/* Hide Streamlit "Press Enter to submit form" helper so it doesn't overlap inputs */
[data-testid="InputInstructions"],
[data-testid="stWidgetLabelHelp"],
.stTextInput [data-testid="InputInstructions"],
.stTextInput div[role="status"] { display: none !important; }

/* ======================= HERO STRIP ======================= */
.hero {
    background: var(--tg-card);
    border: 1px solid var(--tg-border-soft);
    border-radius: 14px;
    box-shadow: var(--tg-shadow);
    padding: 18px 22px;
    margin: 14px 0 18px 0;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: ''; position: absolute; top:0; left:0; right:0; height:2px;
    background: linear-gradient(90deg, transparent, var(--tg-gold), transparent);
    opacity: 0.5;
}
.hero h1 {
    color: var(--tg-ink); font-size: 24px; font-weight:700;
    margin:0; letter-spacing:-0.5px;
}
.hero .crumb {
    color: var(--tg-gold); font-size: 13px; font-weight:600;
    margin-top: 4px; letter-spacing: 0.04em; text-transform: uppercase;
    font-family: 'JetBrains Mono', monospace;
}

/* ======================= SECTION TITLES ======================= */
.section-title {
    background: rgba(200,135,26,0.06);
    border-left: 3px solid var(--tg-gold);
    color: var(--tg-ink);
    border-radius: 8px;
    padding: 9px 14px;
    font-weight: 700;
    font-size: 0.92rem;
    letter-spacing: 0.02em;
    margin-bottom: 0.9rem;
}
.section-title .section-sub {
    font-weight: 500; color: var(--tg-muted); font-size: 0.78rem;
    letter-spacing: 0.02em; margin-left: 4px;
}

/* ======================= CARDS ======================= */
.card,
[class*="st-key-top_pattern_"] {
    background: var(--tg-card);
    border: 1px solid var(--tg-border-soft);
    border-radius: 14px;
    box-shadow: var(--tg-shadow);
    color: var(--tg-ink);
    position: relative;
    padding: 14px 18px 12px 18px;
    margin-bottom: 12px;
}
.card::before,
[class*="st-key-top_pattern_"]::before {
    content:''; position:absolute; top:0; left:0; right:0; height:2px;
    background: linear-gradient(90deg, transparent, var(--tg-gold), transparent);
    opacity: 0.45;
    border-radius: 14px 14px 0 0;
}
/* Investigate button — gold gradient, sits at the bottom-right of each card */
[class*="st-key-investigate_"] button {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
    color: #fff !important;
    border: 1px solid var(--tg-gold) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    padding: 7px 14px !important;
    height: 36px !important;
    font-size: 13px !important;
    box-shadow: 0 2px 8px rgba(200,135,26,0.25) !important;
}
[class*="st-key-investigate_"] button:hover {
    filter: brightness(1.08);
    color:#fff !important;
    border-color: var(--tg-gold) !important;
    transform: none !important;
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
}
.pattern-pill {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%);
    color:#fff; padding: 6px 14px; border-radius: 6px;
    font-size: 14px; font-weight: 700; display:inline-block;
    margin-bottom: 10px; letter-spacing: 0.06em;
    box-shadow: 0 2px 6px rgba(200,135,26,0.25);
    font-family: 'JetBrains Mono', monospace;
}
.card-title { font-size: 16px; font-weight: 700; color:var(--tg-ink); line-height: 1.3; margin: 4px 0 4px 0; }
.card-sub {
    font-size: 11px; color: var(--tg-muted); margin-bottom: 8px;
    font-family: 'JetBrains Mono', monospace; letter-spacing: 0.04em; text-transform: uppercase;
}
.card-stat { font-size: 13px; color: var(--tg-ink-2); margin-bottom: 10px; font-weight: 600; }

/* ======================= BUTTONS ======================= */
.stButton > button {
    background: #F0F2F8 !important;
    color: var(--tg-ink) !important;
    border: 1px solid rgba(0,0,0,0.10) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    padding: 7px 18px !important;
    box-shadow: none !important;
    transition: filter .15s, transform .1s, box-shadow .15s !important;
}
.stButton > button:hover {
    background: var(--tg-gold-dim) !important;
    border-color: var(--tg-gold) !important;
    color: var(--tg-gold) !important;
    transform: translateY(-1px);
}
.stButton > button:focus-visible {
    box-shadow: var(--tg-glow) !important; outline: none !important;
}

/* Primary CTA — gold gradient */
.dark-btn .stButton > button,
.banner-btn .stButton > button {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
    color:#fff !important;
    border: 1px solid var(--tg-gold) !important;
    box-shadow: 0 2px 8px rgba(200,135,26,0.25) !important;
    width: 100% !important;
    padding: 12px !important;
    font-weight: 700 !important;
    border-radius: 8px !important;
}
.dark-btn .stButton > button:hover,
.banner-btn .stButton > button:hover {
    filter: brightness(1.08);
    box-shadow: 0 4px 14px rgba(200,135,26,0.35) !important;
    color:#fff !important;
}
.banner-btn .stButton > button { padding: 14px !important; font-size: 15px !important; }

/* Download button */
[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
    color:#fff !important; border: 1px solid var(--tg-gold) !important;
    border-radius: 8px !important; font-weight: 700 !important;
    box-shadow: 0 2px 8px rgba(200,135,26,0.25) !important;
    padding: 8px 22px !important;
}
[data-testid="stDownloadButton"] > button:hover {
    filter: brightness(1.08);
    box-shadow: 0 4px 14px rgba(200,135,26,0.35) !important;
}

/* ======================= INPUTS / SELECTBOX ======================= */
[data-testid="stTextInput"] input,
[data-testid="stPassword"] input,
.stTextInput input {
    background: #FFFFFF !important;
    color: var(--tg-ink) !important;
    border: 1px solid rgba(0,0,0,0.12) !important;
    border-radius: 8px !important;
    padding: 9px 12px !important;
    font-size: 14px !important;
    font-family: 'Space Grotesk', sans-serif !important;
}
[data-testid="stTextInput"] input:focus,
.stTextInput input:focus {
    border-color: var(--tg-gold) !important;
    box-shadow: var(--tg-glow) !important;
    outline: none !important;
}

[data-baseweb="select"] > div,
[data-baseweb="select"] [role="combobox"] {
    background: #FFFFFF !important;
    border: 1px solid rgba(0,0,0,0.12) !important;
    border-radius: 8px !important;
    color: var(--tg-ink) !important;
    min-height: 38px !important;
}
[data-baseweb="select"] > div:focus-within {
    border-color: var(--tg-gold) !important;
    box-shadow: var(--tg-glow) !important;
}

/* form labels */
.stTextInput label, .stSelectbox label, .stCheckbox label {
    color: var(--tg-ink-2) !important;
    font-size: 0.82rem !important;
    font-weight: 600 !important;
}

/* checkbox */
.stCheckbox [data-baseweb="checkbox"] [data-checked="true"] {
    background-color: var(--tg-gold) !important;
    border-color: var(--tg-gold) !important;
}

/* ======================= LOGIN ======================= */
/* Style the Streamlit form itself as the login card */
[data-testid="stForm"] {
    background: var(--tg-card) !important;
    border: 1px solid var(--tg-border-soft) !important;
    border-radius: 16px !important;
    padding: 28px 32px 24px 32px !important;
    box-shadow: 0 8px 32px rgba(0,0,0,0.08) !important;
    position: relative;
    margin-top: 6vh;
}
[data-testid="stForm"]::before {
    content:''; position:absolute; top:0; left:0; right:0; height:2px;
    background: linear-gradient(90deg, transparent, var(--tg-gold), transparent);
    opacity: 0.7;
    border-radius: 16px 16px 0 0;
}
.login-header { text-align: center; margin-bottom: 18px; }
.login-logo {
    width:56px; height:56px; border-radius: 12px; margin: 0 auto 10px auto;
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%);
    display:flex; align-items:center; justify-content:center; font-size: 26px;
    box-shadow: 0 4px 14px rgba(200,135,26,0.35);
}
.login-title {
    font-size: 19px; font-weight: 700;
    color: var(--tg-ink); letter-spacing: 0.02em;
}

/* Form submit button — gold gradient */
[data-testid="stFormSubmitButton"] > button {
    background: linear-gradient(135deg, var(--tg-gold) 0%, #A06B10 100%) !important;
    color: #fff !important;
    border: 1px solid var(--tg-gold) !important;
    border-radius: 8px !important;
    font-weight: 700 !important;
    width: 100% !important;
    padding: 11px !important;
    box-shadow: 0 2px 8px rgba(200,135,26,0.25) !important;
    margin-top: 6px;
}
[data-testid="stFormSubmitButton"] > button:hover {
    filter: brightness(1.08);
    box-shadow: 0 4px 14px rgba(200,135,26,0.35) !important;
    color:#fff !important;
    border-color: var(--tg-gold) !important;
}

/* ======================= PIVOT TABLE ======================= */
.pivot-wrap {
    background: var(--tg-card);
    border-radius: 14px;
    padding: 12px;
    border: 1px solid var(--tg-border-soft);
    box-shadow: var(--tg-shadow);
    position: relative;
    max-height: calc(100vh - 170px);
    height: calc(100vh - 170px);
    display: flex;
    flex-direction: column;
    overflow: hidden;
}
.pivot-wrap::before {
    content:''; position:absolute; top:0; left:0; right:0; height:2px;
    background: linear-gradient(90deg, transparent, var(--tg-gold), transparent);
    opacity: 0.35;
    border-radius: 14px 14px 0 0;
    z-index: 2;
}
/* Split table: thead stays put, tbody scrolls. Columns align via fixed widths. */
.pivot-scroll { display: contents; }
table.pivot { display: flex; flex-direction: column; flex: 1; min-height: 0; width: 100%; }
table.pivot thead {
    display: block; flex: 0 0 auto;
    background: #E8EAF2;
    border-bottom: 2px solid var(--tg-border);
}
table.pivot tbody {
    display: block; flex: 1 1 auto; overflow-y: auto; overflow-x: hidden;
    min-height: 0;
}
table.pivot thead tr, table.pivot tbody tr {
    display: table; table-layout: fixed; width: 100%;
}
/* Dashboard summary pivot: Pattern | Description | 5 DISCOMs */
.pivot-summary table.pivot th:nth-child(1),
.pivot-summary table.pivot td:nth-child(1) { width: 16%; text-align:left; }
.pivot-summary table.pivot th:nth-child(2),
.pivot-summary table.pivot td:nth-child(2) { width: 26%; text-align:left; }
.pivot-summary table.pivot th:nth-child(n+3),
.pivot-summary table.pivot td:nth-child(n+3) { width: 11.6%; }
/* Drilldown month pivot: Month | 5 DISCOMs */
.pivot-month table.pivot th:nth-child(1),
.pivot-month table.pivot td:nth-child(1) { width: 16%; }
.pivot-month table.pivot th:nth-child(n+2),
.pivot-month table.pivot td:nth-child(n+2) { width: 16.8%; }
table.pivot tbody::-webkit-scrollbar { width: 8px; }
table.pivot tbody::-webkit-scrollbar-thumb { background: var(--tg-border); border-radius: 4px; }
table.pivot tbody::-webkit-scrollbar-track { background: transparent; }
.pivot-head-discom { font-weight:700; color: var(--tg-ink); font-size: 11.5px; }
.pivot-head-sub {
    font-weight: 500; font-size:9.5px;
    color: var(--tg-muted); display:block; margin-top: 3px;
    letter-spacing: 0.06em; text-transform: uppercase;
}
.edit-pivot-btn {
    display:inline-flex; gap:8px; align-items:center;
    background: var(--tg-gold-dim);
    border:1px solid var(--tg-border);
    padding:5px 12px; border-radius:6px;
    font-size:12px; color: var(--tg-gold); margin: 8px 0 8px 4px;
    font-family: 'JetBrains Mono', monospace; font-weight: 600;
    letter-spacing: 0.04em;
}
table.pivot {
    width:100%; border-collapse: collapse; font-size: 13px;
    color: var(--tg-ink-2);
}
table.pivot th, table.pivot td {
    padding: 11px 14px; text-align: right; vertical-align: middle;
    border-bottom: 1px solid var(--tg-border-soft);
}
table.pivot th {
    color: var(--tg-ink); background: var(--tg-navy-3);
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.70rem; font-weight: 700;
    letter-spacing: 0.06em; text-transform: uppercase;
}
table.pivot td.pattern-cell, table.pivot th.pattern-cell { text-align:left; }
table.pivot td.pattern-cell b { color: var(--tg-gold); font-family: 'JetBrains Mono', monospace; font-size: 12px; }
table.pivot th.discom-head {
    text-align: center;
    border-bottom: 2px solid var(--tg-border);
}
table.pivot th.sub-head {
    font-weight: 500; font-size:10.5px;
    color: var(--tg-muted);
    background: var(--tg-card);
    border-bottom: 2px solid var(--tg-border);
}
table.pivot tr:nth-child(even) td { background: #F9FAFB; }
table.pivot tr:hover td { background: rgba(200,135,26,0.06); color: var(--tg-ink); }

/* ======================= DATAFRAME ======================= */
[data-testid="stDataFrame"] {
    background: var(--tg-card);
    border-radius: 12px;
    border: 1px solid var(--tg-border-soft);
    box-shadow: var(--tg-shadow);
    overflow: hidden;
}
/* Accounts page — clamp dataframe to viewport (leave room for filter row) */
.st-key-accounts_table [data-testid="stDataFrame"],
.st-key-accounts_table [data-testid="stDataFrame"] > div {
    max-height: calc(100vh - 320px) !important;
    height: calc(100vh - 320px) !important;
}
/* Filter row spacing on accounts page */
.st-key-accounts_filters { margin-bottom: 6px; }

/* ======================= CAPTIONS ======================= */
[data-testid="stCaptionContainer"], .stCaption {
    color: var(--tg-muted) !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.74rem !important;
    letter-spacing: 0.04em;
}
</style>
"""


def inject():
    st.markdown(CSS, unsafe_allow_html=True)


def app_bar(active: str = "dashboard"):
    """Top app bar — Dashboard + Accounts tabs + Logout (Patterns tab hidden for now)."""

    def _tab(label: str, page: str, base_key: str, is_active: bool):
        key = f"{base_key}_active" if is_active else base_key
        if st.button(label, key=key, use_container_width=True):
            st.switch_page(page)

    with st.container(key="navbar"):
        c1, c2, c3, c4, c5 = st.columns([3.4, 1.2, 1.2, 1.4, 1], gap="small", vertical_alignment="center")
        with c1:
            st.markdown(
                '<div class="app-bar-title">'
                '<span class="brand-mark">🛡️</span>'
                '<span>CONTINUOUS AUDIT AGENT</span>'
                '<span class="title-pill">v1.0</span>'
                "</div>",
                unsafe_allow_html=True,
            )
        with c2:
            _tab("🏠  Dashboard", "pages/1_dashboard.py", "navbar_home", active == "dashboard")
        with c3:
            _tab("📋  Accounts", "pages/3_account_details.py", "navbar_accounts", active == "accounts")
        with c4:
            st.markdown(
                '<div class="app-bar-user"><span class="user-chip">&#128100; demo</span></div>',
                unsafe_allow_html=True,
            )
        with c5:
            if st.button("⎋ Logout", key="navbar_logout", use_container_width=True):
                do_logout()
                st.switch_page("app.py")


def hero(title="Continuous Audit", crumb=None):
    crumb_html = f'<div class="crumb">{crumb}</div>' if crumb else ""
    st.markdown(
        f"""
        <div class="hero">
            <h1>{title}</h1>
            {crumb_html}
        </div>
        """,
        unsafe_allow_html=True,
    )
