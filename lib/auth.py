"""Simple session-state auth — refresh shows login, logout returns to login."""
import streamlit as st


def protect():
    if not st.session_state.get("authed"):
        st.switch_page("app.py")


def do_login(user: str = "demo"):
    st.session_state["authed"] = True
    st.session_state["remember_user"] = user


def do_logout():
    for k in list(st.session_state.keys()):
        del st.session_state[k]
