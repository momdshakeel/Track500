"""Optional polished entry point for the MarketPulse Streamlit app.

Run with ``streamlit run redesigned_app.py``. The original ``app.py`` stays
available and unchanged; this wrapper reuses its real data, filters, scans,
charts, dialogs, and tables while applying a refreshed responsive dashboard skin.
"""

from pathlib import Path
import runpy

import streamlit as st
import ui


_REDESIGN_CSS = r"""
<style>
:root {
  --mp-bg: var(--background-color, #f4f7fc);
  --mp-surface: var(--secondary-background-color, #fff);
  --mp-text: var(--text-color, #101c30);
  --mp-accent: var(--primary-color, #0284c7);
  --mp-line: color-mix(in srgb, var(--mp-text) 13%, transparent);
  --mp-soft: color-mix(in srgb, var(--mp-text) 4%, var(--mp-surface));
  --mp-radius: 16px;
}
.stApp {
  background:
    radial-gradient(900px 420px at 5% -12%, color-mix(in srgb,var(--mp-accent) 9%,transparent),transparent 68%),
    var(--mp-bg);
}
[data-testid="stMainBlockContainer"] {
  max-width: 1560px;
  padding-top: 1.15rem;
}
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] {
  gap: 1rem;
}

/* Compact, polished brand heading and live-data pills. */
.mp-brand { padding: .35rem 0 .55rem; }
.mp-brand h1 {
  font-size: clamp(1.35rem, 2vw, 1.8rem) !important;
  letter-spacing: -.045em !important;
  font-weight: 800 !important;
}
.mp-brand h1:before {
  width: 34px !important; height: 34px !important; border-radius: 10px !important;
  background: linear-gradient(135deg,var(--mp-accent),#7c3aed) !important;
  box-shadow: 0 7px 18px color-mix(in srgb,var(--mp-accent) 25%,transparent);
}
.mp-brand p { font-size: .79rem !important; }
.pillrow { gap: 7px !important; padding: 3px 0 7px !important; }
.pillrow span {
  padding: 5px 10px !important; border-radius: 999px !important;
  background: var(--mp-surface) !important; border-color: var(--mp-line) !important;
  box-shadow: 0 2px 8px color-mix(in srgb,var(--mp-text) 5%,transparent);
}

/* Feature the real scan counts as elevated dashboard cards. */
.kpis { gap: 10px !important; }
.kpi {
  position: relative; overflow: hidden; min-height: 92px;
  padding: 13px 13px 12px 16px !important;
  border: 1px solid var(--mp-line) !important;
  border-top: 1px solid var(--mp-line) !important;
  border-radius: 14px !important;
  background: linear-gradient(155deg,var(--mp-surface),var(--mp-soft)) !important;
  box-shadow: 0 4px 14px color-mix(in srgb,var(--mp-text) 5%,transparent);
  transition: transform .16s ease, box-shadow .16s ease;
}
.kpi:before {
  content: ""; position: absolute; inset: 0 auto 0 0; width: 4px;
  background: linear-gradient(180deg,var(--mp-accent),#7c3aed);
}
.kpi:hover { transform: translateY(-2px); box-shadow: 0 10px 24px color-mix(in srgb,var(--mp-text) 10%,transparent); }
.kpi .l { font-size: .65rem !important; font-weight: 750 !important; letter-spacing: .075em !important; }
.kpi .v { font-size: clamp(1.35rem,2vw,1.8rem) !important; font-weight: 800 !important; letter-spacing: -.04em; }
.kpi .s { font-size: .68rem !important; }

/* The existing Streamlit screen selector becomes the top-level pill navigation.
   Keeping this native control means keyboard access and app state continue to work. */
.st-key-screen-tabs {
  position: sticky; top: 0; z-index: 20; padding: 0 10px;
  border: 1px solid var(--mp-line); border-radius: 14px;
  background: color-mix(in srgb,var(--mp-bg) 91%,transparent);
  -webkit-backdrop-filter: blur(14px); backdrop-filter: blur(14px);
  box-shadow: 0 5px 18px color-mix(in srgb,var(--mp-text) 5%,transparent);
}
.st-key-screen-tabs [role="radiogroup"] {
  display: flex !important; flex-wrap: nowrap !important; gap: 5px !important;
  overflow-x: auto; scrollbar-width: thin; border: 0 !important;
}
.st-key-screen-tabs button {
  flex: 0 0 auto; border: 1px solid transparent !important; border-radius: 999px !important;
  padding: 8px 13px !important; min-height: 36px !important;
  background: transparent !important; color: var(--mp-text) !important;
  transition: background .14s ease, color .14s ease, border-color .14s ease;
}
.st-key-screen-tabs button:hover {
  background: color-mix(in srgb,var(--mp-accent) 9%,var(--mp-surface)) !important;
  border-color: var(--mp-line) !important;
}
.st-key-screen-tabs button[aria-checked="true"],
.st-key-screen-tabs button[aria-pressed="true"],
.st-key-screen-tabs button[data-testid$="Active"] {
  background: var(--mp-accent) !important; color: #fff !important;
  border-color: var(--mp-accent) !important;
  box-shadow: 0 4px 12px color-mix(in srgb,var(--mp-accent) 25%,transparent);
}
.st-key-screen-tabs button p { font-size: .78rem !important; font-weight: 700 !important; }

/* Refined view header, controls, tables and chart panels. */
.st-key-view-row {
  padding: 10px 12px; border: 1px solid var(--mp-line); border-radius: 13px;
  background: var(--mp-surface); box-shadow: 0 3px 12px color-mix(in srgb,var(--mp-text) 4%,transparent);
}
.viewhead > b { font-size: 1.05rem !important; letter-spacing: -.02em; }
.stButton > button, .stDownloadButton > button {
  border-radius: 10px !important; font-weight: 650 !important;
  transition: transform .14s ease, box-shadow .14s ease;
}
.stButton > button:hover, .stDownloadButton > button:hover { transform: translateY(-1px); }
div[data-baseweb="select"] > div, .stTextInput input, .stNumberInput input {
  border-radius: 10px !important;
}
[data-testid="stSidebar"] {
  border-right: 1px solid var(--mp-line);
  background: color-mix(in srgb,var(--mp-surface) 94%,var(--mp-bg));
}
[data-testid="stDataFrame"], iframe {
  border-radius: 12px;
}
@media (max-width: 900px) {
  [data-testid="stMainBlockContainer"] { padding-left: .8rem; padding-right: .8rem; }
  .st-key-screen-tabs { top: 0; padding: 0 6px; }
  .st-key-screen-tabs button { padding: 7px 10px !important; }
}
@media (max-width: 640px) {
  .kpis { grid-template-columns: repeat(2,minmax(0,1fr)) !important; gap: 7px !important; }
  .kpi { min-height: 78px; padding: 10px 9px 9px 13px !important; }
  .kpi .v { font-size: 1.35rem !important; }
  .st-key-screen-tabs { margin-left: -.25rem; margin-right: -.25rem; }
  .st-key-view-row { padding: 8px; }
}
@media (prefers-reduced-motion: reduce) {
  *, *:before, *:after { transition-duration: .01ms !important; }
}
</style>
"""


_original_inject_css = ui.inject_css


def _inject_redesigned_css(font: str, hide_sidebar: bool = False) -> None:
    """Keep the app's font/theme styling and layer on the refreshed dashboard UI."""
    _original_inject_css(font, hide_sidebar=hide_sidebar)
    st.markdown(_REDESIGN_CSS, unsafe_allow_html=True)


ui.inject_css = _inject_redesigned_css

# Execute the original entry point on every Streamlit rerun. A normal import
# runs it just once because Python caches imported modules; widget interactions
# would then rerun this wrapper without rendering the app again.
runpy.run_path(str(Path(__file__).with_name("app.py")), run_name="__main__")
