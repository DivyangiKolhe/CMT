from __future__ import annotations
from pathlib import Path
import re
import pandas as pd
import streamlit as st

DATA = Path(__file__).resolve().parent.parent / "data"
DISCOMS = ["DVVNL", "KESCO", "MVVNL", "PUVNL", "PVVNL"]


def _parse_counts_str(s: str) -> dict[str, int]:
    out = {}
    for line in str(s).split("\n"):
        m = re.match(r"\s*([A-Z]+)\s*-?\s*([\d,]+)\s*", line)
        if m:
            out[m.group(1).strip()] = int(m.group(2).replace(",", ""))
    return out


@st.cache_data(show_spinner=False)
def load_pattern_summary() -> pd.DataFrame:
    """Wide DataFrame: Pattern, PatternNum, Description, DVVNL..PVVNL, Total."""
    df = pd.read_excel(DATA / "kpi_counts.xlsx", sheet_name="Dec Counts")
    rows = []
    for _, r in df.iterrows():
        kpi_num = int(re.search(r"(\d+)", str(r["KPI"])).group(1))
        counts = _parse_counts_str(r["DISCOM Wise Counts"])
        rec = {
            "Pattern": f"Pattern-{kpi_num:02d}",
            "PatternNum": kpi_num,
            "Description": str(r["Issue"]).strip(),
        }
        for d in DISCOMS:
            rec[d] = counts.get(d, 0)
        rec["Total"] = sum(counts.values())
        rows.append(rec)
    return pd.DataFrame(rows).sort_values("Total", ascending=False).reset_index(drop=True)
