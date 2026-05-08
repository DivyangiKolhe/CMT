import streamlit as st

from lib.styles import inject
from lib.auth import do_login

st.set_page_config(
    page_title="Continuous Audit Agent",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
inject()


def _ensure_state():
    st.session_state.setdefault("authed", False)
    st.session_state.setdefault("remember_user", "")


def _login():
    cols = st.columns([1, 1.1, 1])
    with cols[1]:
        with st.form("login_form", clear_on_submit=False):
            st.markdown(
                """
                <div class="login-header">
                    <div class="login-logo">🛡️</div>
                    <div class="login-title">Continuous Audit Agent</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            user = st.text_input(
                "Username",
                value=st.session_state.get("remember_user", ""),
                placeholder="Username",
            )
            pwd = st.text_input(
                "Password",
                type="password",
                placeholder="Password",
            )
            remember = st.checkbox("Remember username", value=True)
            submitted = st.form_submit_button("Sign In", use_container_width=True)

        if submitted:
            if user == "demo" and pwd == "demo":
                do_login(user if remember else "demo")
                st.switch_page("pages/1_dashboard.py")
            else:
                st.error("Invalid credentials. Use demo / demo.")


def main():
    _ensure_state()
    if st.session_state.authed:
        st.switch_page("pages/1_dashboard.py")
    else:
        _login()


if __name__ == "__main__":
    main()
