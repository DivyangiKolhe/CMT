# Continuous Audit Agent

A Streamlit-based dashboard demo showing pattern-based audit findings across 5 DISCOMs (electricity distribution companies).

Two screens: **login** → **dashboard**.

---

## Prerequisites

- Python **3.10+** (3.11 / 3.12 / 3.13 all work)
- `pip` available on the command line

Check:

```bash
python3 --version
pip --version
```

---

## Installation

From the project root (`py-div/`):

```bash
pip install -r requirements.txt
```

If your distro complains with `error: externally-managed-environment` (Debian/Ubuntu/Fedora often do), either use a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Or, only if you understand the implications, force install:

```bash
pip install --break-system-packages -r requirements.txt
```

Dependencies installed: `streamlit`, `pandas`, `numpy`, `openpyxl`, `xlsxwriter`.

---

## Running

```bash
python3 -m streamlit run app.py
```

The terminal will print:

```
Local URL:   http://localhost:8501
Network URL: http://<your-ip>:8501
```

Open `http://localhost:8501` in any modern browser.

To run on a different port (e.g., 8501 is busy):

```bash
python3 -m streamlit run app.py --server.port 8502
```

---

## Login

| Field    | Value  |
|----------|--------|
| Username | `demo` |
| Password | `demo` |

The session is persisted via a browser cookie (`ca_session`), valid for 24 hours. Refreshing the page or revisiting `localhost:8501/` keeps you logged in until you click **Logout**.

---

## What you should see

1. **Login screen** — gold-accented card with username/password.
2. **Dashboard** — top app bar (Dashboard tab + Logout), then:
   - **Left**: scrollable pivot table of 12 patterns × 5 DISCOMs with impacted-account counts.
   - **Right**: cards for the **Top 2 patterns** with an **Investigate ›** button each.
3. Clicking **Investigate ›** is a stub — it prints `navigated → Pattern-XX` to the terminal and shows a brief toast in the UI. No further navigation is wired up in this demo.

---

## Project layout

```
py-div/
├── app.py                       # entry point — login screen
├── pages/
│   └── 1_dashboard.py           # dashboard (Streamlit auto-discovers pages/*)
├── lib/
│   ├── auth.py                  # cookie-based login/logout helpers
│   ├── data_loader.py           # cached Excel → DataFrame loader
│   └── styles.py                # CSS + reusable app_bar() component
├── data/
│   └── kpi_counts.xlsx          # source data (12 KPIs × 5 DISCOMs)
├── .streamlit/config.toml       # forces light theme + gold primary
├── requirements.txt
└── README.md
```

---

## Troubleshooting

**Browser shows the login screen even though I just signed in.**
You may have third-party cookies blocked or strict tracking protection. Allow cookies for `localhost`. The cookie name is `ca_session`.

**`ModuleNotFoundError: No module named 'streamlit'`**
Dependencies didn't install. Re-run the install step. If using a venv, make sure it's activated (`source .venv/bin/activate`).

**Inputs render dark / unreadable.**
Force-refresh the page (Ctrl/Cmd+Shift+R). The included `.streamlit/config.toml` pins the light theme but a stale CSS cache can override it on first load.

**Port already in use.**
Start with `--server.port <free-port>` (see Running section).

**Streamlit deprecation warning about `st.components.v1.html`.**
Cosmetic. Will be addressed before the 2026-06-01 removal date.
