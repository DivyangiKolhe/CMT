from io import BytesIO
import pandas as pd
import streamlit as st

from lib.styles import inject, app_bar
from lib.auth import protect

st.set_page_config(
    page_title="Continuous Audit Agent · Account Details",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)
inject()
protect()
app_bar(active="accounts")


# ── Fixed demo dataset ─────────────────────────────────────────────────────
PATTERN = "Pattern-08"
DESCRIPTION = "Temporary Disconnected Accounts Billed on Energy Charges"
DISCOM = "DVVNL"
MONTH = "Dec-25"
TARIFF = "HV2"
ST_TYPE = "10"

ACCOUNT_IDS = [
    "5398871923", "7030242386", "9984097615", "5486715755", "7861041822",
    "3398371735", "5780849849", "8457126862", "3082320957", "8096279846",
    "5703805245", "5329612156", "4536857640", "8467534955", "9034983603",
    "6321537000", "4386499463", "5592350317", "9322059364", "8943823834",
    "4562832303", "2669994128",  "894025632", "8700413030", "9205270788",
    "4990866186", "5872672295",  "241852973", "6501998072", "1275031797",
    "1771139700", "6518986812", "4395127014",  "956166712", "6375907867",
    "1627947265", "3870698256", "4785709338", "8054313122", "4597108400",
    "9905451908", "9603856874", "2018906816", "6043943232",   "91295960",
    "2591416571", "6533029581", "7515296112", "6999551106", "9972640121",
    "5892937828", "7161313238", "9148346000", "5269648921",  "878035682",
    "3968652468", "2148863792", "2814440775", "5609593891", "3238886107",
    "9050286000", "8211076754", "7087537851", "7433563719", "7611946000",
    "203946988",  "8737635077", "3947071787", "7343301039", "4381050694",
    "2996756613", "3826445147",  "190258511", "4484973704", "6479003678",
    "4661249849", "6889035982", "5970912750", "9349380583", "4497232969",
    "4174825140", "8977006429", "2413247456", "4911320717",   "44694506",
    "9801857365", "4775603546", "6530679301", "6477242540", "3107295440",
    "5341914778", "1209006688", "6524456486", "1395268469", "8492087037",
    "4182638203", "1394969785", "5524386000", "5522913004", "5565058845",
]


@st.cache_data(show_spinner=False)
def build_demo_rows() -> pd.DataFrame:
    rows = [
        {
            "Month":             MONTH,
            "Discom":            DISCOM,
            "Customer Category": TARIFF,
            "ST Code":           f"ST{ST_TYPE}",
            "Account":           acct,
            "Pattern":           PATTERN,
            "Description":       DESCRIPTION,
            "Tariff Type":       TARIFF,
            "ST Type":           ST_TYPE,
        }
        for acct in ACCOUNT_IDS
    ]
    return pd.DataFrame(rows)


def _to_excel(df: pd.DataFrame) -> bytes:
    buf = BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as writer:
        df.to_excel(writer, sheet_name="Accounts", index=False)
        ws = writer.sheets["Accounts"]
        for i, col in enumerate(df.columns, start=1):
            width = max(12, min(36, max(len(str(col)), df[col].astype(str).map(len).max()) + 2))
            ws.column_dimensions[ws.cell(row=1, column=i).column_letter].width = width
    buf.seek(0)
    return buf.getvalue()


df = build_demo_rows()

st.markdown(
    f'<div class="section-title">Account Details '
    f'<span class="section-sub">— {PATTERN} · {DISCOM} · {MONTH} · {len(df)} accounts</span></div>',
    unsafe_allow_html=True,
)

# ── Filters row (visible for demo; values are pre-selected to match dataset) ──
DISCOM_OPTS  = ["DVVNL", "KESCO", "MVVNL", "PUVNL", "PVVNL"]
MONTH_OPTS   = ["Dec-25", "Nov-25", "Oct-25", "Sep-25", "Aug-25", "Jul-25"]
TARIFF_OPTS  = [
    "HV2 - Large/Heavy Industries",
    "HV1 - HT Industrial",
    "HV3 - Lift Irrigation",
    "LMV1 - Domestic Light/Fan",
    "LMV2 - Non-Domestic Light/Fan",
    "LMV3 - Public Lamps",
    "LMV4 - Public Institutions",
    "LMV5 - Private Institutions",
    "LMV6 - Temporary Supply",
    "LMV7 - Public Water Works",
    "LMV9 - Industrial",
    "LMV10 - Mixed Load",
    "LMV11 - Bulk Loads",
]
SUPPLY_OPTS  = [
    "ST10 - Urban till 10KW",
    "ST11 - Rural Domestic",
    "ST20 - Commercial",
    "ST22 - Commercial > 10KW",
    "ST24 - Public Lighting",
    "ST27 - Power-loom",
    "ST40 - Mixed Load",
    "ST41 - Public Water Works",
    "ST42 - Government Tubewells",
    "ST46 - Bulk Domestic",
    "ST47 - Lift Irrigation",
    "ST60 - Industrial Small",
    "ST62T - Temporary Supply",
    "ST64 - Heavy Industrial",
    "ST92 - Govt Offices",
    "ST100 - Bulk Domestic",
    "ST104 - LMV-10",
]
PATTERN_OPTS = [
    "Pattern-01 — Billing Issue due to parameter mismatch",
    "Pattern-02 — Mismatch between Load & Supply Type",
    "Pattern-03 — Mismatch between Load & Supply Type (ST-20)",
    "Pattern-04 — Deposit Different than Supply Order",
    "Pattern-05 — Load Change History",
    "Pattern-06 — Final Bills without Fixed Charges",
    "Pattern-07 — Decimal Reads / DialOver Consumption",
    "Pattern-08 — Temporary Disconnected Accounts Billed on Energy Charges",
    "Pattern-09 — Discontinued Supply Types",
    "Pattern-10 — Postpaid Active Accounts Unbilled",
    "Pattern-11 — No 1st Bill Generated on Postpaid Accounts",
    "Pattern-12 — Bills from Service Date",
]
# Pre-select Pattern-08 so it matches the demo dataset
PATTERN_DEFAULT_IDX = 7

with st.container(key="accounts_filters"):
    f1, f2, f3, f4, f5 = st.columns([1, 1, 1.4, 1.4, 1.8], gap="small")
    with f1: st.selectbox("Discom",             DISCOM_OPTS,  index=0, key="flt_discom")
    with f2: st.selectbox("Month",              MONTH_OPTS,   index=0, key="flt_month")
    with f3: st.selectbox("Consumer Categories", TARIFF_OPTS, index=0, key="flt_tariff")
    with f4: st.selectbox("Supply Type",        SUPPLY_OPTS,  index=0, key="flt_supply")
    with f5: st.selectbox("Pattern",            PATTERN_OPTS, index=PATTERN_DEFAULT_IDX, key="flt_pattern")

cap_col, dl_col = st.columns([3, 1])
with cap_col:
    st.caption(f"Showing {len(df):,} accounts impacted by {PATTERN} ({DESCRIPTION})")
with dl_col:
    st.download_button(
        label="⬇️ Download as Excel",
        data=_to_excel(df),
        file_name=f"{PATTERN}_{DISCOM}_{MONTH}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        use_container_width=True,
    )

with st.container(key="accounts_table"):
    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True,
        height=10000,  # large; CSS clamps to viewport
        column_config={"Account": st.column_config.NumberColumn("Account", format="%d")},
    )
