import streamlit as st

from lib.styles import inject, app_bar
from lib.auth import protect
from lib.data_loader import load_pattern_summary, DISCOMS

st.set_page_config(
    page_title="Continuous Audit Agent · Dashboard",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
inject()
protect()
app_bar(active="dashboard")

summary = load_pattern_summary()


def _fmt(n):
    return f"{int(n):,}" if n else "0"


def _pivot_html(df):
    head = (
        '<div class="pivot-wrap pivot-summary">'
        '<table class="pivot"><thead><tr>'
        '<th class="pattern-cell">Pattern</th>'
        '<th class="pattern-cell">Description</th>'
    )
    for d in DISCOMS:
        head += (
            f'<th><span class="pivot-head-discom">{d}</span>'
            f'<span class="pivot-head-sub">Impacted Accounts</span></th>'
        )
    head += "</tr></thead><tbody>"

    body = ""
    for _, r in df.iterrows():
        body += (
            f'<tr><td class="pattern-cell"><b>{r["Pattern"]}</b></td>'
            f'<td class="pattern-cell">{r["Description"]}</td>'
        )
        for d in DISCOMS:
            body += f"<td>{_fmt(r[d])}</td>"
        body += "</tr>"
    body += "</tbody></table></div>"
    return head + body


left, right = st.columns([4, 2], gap="large")

with left:
    st.markdown(
        '<div class="section-title">Patterns Identified in Current Month '
        '<span class="section-sub">— with impacted accounts count</span></div>',
        unsafe_allow_html=True,
    )
    st.markdown(_pivot_html(summary), unsafe_allow_html=True)
    st.caption(f"1 - {len(summary)}")

with right:
    st.markdown(
        '<div class="section-title">Top Patterns Identified '
        '<span class="section-sub">— with impacted accounts count</span></div>',
        unsafe_allow_html=True,
    )
    with st.container(key="top_patterns_scroll"):
        top3 = summary.head(3)
        for idx, r in top3.iterrows():
            pattern_num = f"{r['PatternNum']:02d}"
            with st.container(key=f"top_pattern_{r['PatternNum']}"):
                st.markdown(
                    f"""
                    <div class="pattern-pill">{pattern_num}</div>
                    <div class="card-title">{r['Description']}</div>
                    <div class="card-sub">{r['Pattern']}</div>
                    <div class="card-stat">{_fmt(r['Total'])} across 5 DISCOMs</div>
                    """,
                    unsafe_allow_html=True,
                )
                spacer, btn_col = st.columns([2, 1.2])
                with btn_col:
                    if st.button("Investigate ›", key=f"investigate_{r['PatternNum']}", use_container_width=True):
                        print(f"navigated → {r['Pattern']}")
                        st.toast(f"navigated → {r['Pattern']}", icon="🔎")
