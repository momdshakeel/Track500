"""Optional polished entry point for the MarketPulse Streamlit app.

Deploy this file as the Streamlit main file to use the refreshed top navigation.
The original ``app.py`` remains the source of all data and application behavior.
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
}
.stApp {
  background: radial-gradient(900px 420px at 5% -12%,
      color-mix(in srgb,var(--mp-accent) 9%,transparent),transparent 68%), var(--mp-bg);
}
[data-testid="stMainBlockContainer"] { max-width: 1560px; padding-top: 1.15rem; }
[data-testid="stMainBlockContainer"] > [data-testid="stVerticalBlock"] { gap: 1rem; }

/* Brand and compact real app data status. */
.mp-brand { padding: .2rem 0 .45rem; }
.mp-brand h1 {
  font-size: clamp(1.25rem, 1.8vw, 1.7rem) !important;
  letter-spacing: -.045em !important; font-weight: 800 !important;
}
.mp-brand h1:before {
  width: 35px !important; height: 35px !important; border-radius: 11px !important;
  background: linear-gradient(135deg,var(--mp-accent),#7c3aed) !important;
  box-shadow: 0 7px 18px color-mix(in srgb,var(--mp-accent) 25%,transparent);
}
.mp-brand p { font-size: .76rem !important; }
.pillrow { gap: 7px !important; padding: 3px 0 7px !important; }
.pillrow span {
  padding: 5px 10px !important; border-radius: 999px !important;
  background: var(--mp-surface) !important; border-color: var(--mp-line) !important;
  box-shadow: 0 2px 8px color-mix(in srgb,var(--mp-text) 5%,transparent);
}

/* Actual scan counts remain live and are displayed as dashboard cards. */
.kpis { gap: 10px !important; }
.kpi {
  position: relative; overflow: hidden; min-height: 88px;
  padding: 12px 12px 11px 16px !important;
  border: 1px solid var(--mp-line) !important; border-top: 1px solid var(--mp-line) !important;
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
.kpi .v { font-size: clamp(1.3rem,1.8vw,1.7rem) !important; font-weight: 800 !important; letter-spacing: -.04em; }
.kpi .s { font-size: .68rem !important; }

/* Native Streamlit popovers, styled as the sample's dropdown navigation. */
.st-key-mp-header-nav {
  display:flex; align-items:center; gap:5px; padding:3px 0 8px;
  border-bottom:1px solid var(--mp-line);
}
.st-key-mp-header-nav [data-testid="stPopover"] > button {
  min-height:36px !important; padding:0 12px !important;
  border:1px solid transparent !important; border-radius:999px !important;
  background:transparent !important; font-size:.8rem !important; font-weight:700 !important;
  white-space:nowrap; box-shadow:none !important;
}
.st-key-mp-header-nav [data-testid="stPopover"] > button:hover {
  color:var(--mp-accent) !important;
  background:color-mix(in srgb,var(--mp-accent) 9%,var(--mp-surface)) !important;
  border-color:var(--mp-line) !important;
}
[data-testid="stPopoverBody"] {
  border:1px solid var(--mp-line) !important; border-radius:14px !important;
  background:var(--mp-surface) !important;
  box-shadow:0 14px 38px color-mix(in srgb,var(--mp-text) 12%,transparent) !important;
}
[data-testid="stPopoverBody"] [data-testid="stVerticalBlock"] { gap:.3rem; }
[data-testid="stPopoverBody"] [data-testid="stButton"] > button {
  min-height:39px; justify-content:flex-start; border:0 !important;
  border-radius:9px !important; text-align:left; font-size:.82rem !important;
  font-weight:600 !important; background:transparent !important;
}
[data-testid="stPopoverBody"] [data-testid="stButton"] > button:hover {
  color:var(--mp-accent) !important;
  background:color-mix(in srgb,var(--mp-accent) 8%,var(--mp-surface)) !important;
}
/* The original selector still drives application state; use the dropdowns instead. */
.st-key-screen-tabs { display:none !important; }
.st-key-view-row {
  padding:10px 12px; border:1px solid var(--mp-line); border-radius:13px;
  background:var(--mp-surface); box-shadow:0 3px 12px color-mix(in srgb,var(--mp-text) 4%,transparent);
}
.viewhead > b { font-size:1.05rem !important; letter-spacing:-.02em; }
.stButton > button, .stDownloadButton > button { border-radius:10px !important; font-weight:650 !important; }
div[data-baseweb="select"] > div, .stTextInput input, .stNumberInput input { border-radius:10px !important; }
[data-testid="stSidebar"] {
  border-right:1px solid var(--mp-line);
  background:color-mix(in srgb,var(--mp-surface) 94%,var(--mp-bg));
}
@media (max-width:900px) {
  [data-testid="stMainBlockContainer"] { padding-left:.8rem; padding-right:.8rem; }
  .st-key-mp-header-nav { gap:2px; flex-wrap:wrap; }
  .st-key-mp-header-nav [data-testid="stPopover"] > button { padding:0 8px !important; font-size:.74rem !important; }
}
@media (max-width:640px) {
  .kpis { grid-template-columns:repeat(2,minmax(0,1fr)) !important; gap:7px !important; }
  .kpi { min-height:76px; padding:10px 8px 9px 13px !important; }
  .kpi .v { font-size:1.3rem !important; }
  .st-key-view-row { padding:8px; }
}
@media (prefers-reduced-motion:reduce) { *,*:before,*:after { transition-duration:.01ms !important; } }
</style>
"""


def _set_screen(screen_name: str) -> None:
    """Select one of the screens that the underlying app actually implements."""
    st.session_state["screen_tab"] = screen_name
    st.session_state["_last_screen_tab"] = screen_name


def _popover(container, label: str):
    try:
        return container.popover(label, width="content")
    except TypeError:
        return container.popover(label)


def _redesigned_brand(title: str, tagline: str, description: str) -> None:
    """Render the brand plus dropdown menus wired to the app's native screens."""
    with st.container(key="mp-header-nav"):
        brand_col, scans_col, lists_col, settings_col = st.columns(
            [2.25, 1.0, 1.35, .9], gap="small", vertical_alignment="center"
        )
        with brand_col:
            st.markdown(
                f'<div class="mp-brand"><h1>{title}</h1><p>{tagline}</p>'
                f'<p>{description}</p></div>',
                unsafe_allow_html=True,
            )
        with scans_col:
            with _popover(st, "All Scans ▾"):
                st.caption("SCREENS")
                for label in (
                    "Top Picks", "Momentum Leader", "Trend Template", "VCP Setup",
                    "Volume Breakout", "Stage 1 Bases", "RS Blue Dot", "Breadth & Sectors",
                ):
                    st.button(label, key=f"nav_scan_{label}", use_container_width=True,
                              on_click=_set_screen, args=(label,))
        with lists_col:
            with _popover(st, "Lists & Charts ▾"):
                st.caption("AVAILABLE VIEWS")
                st.button("All Stocks · master list", key="nav_all_stocks", use_container_width=True,
                          on_click=_set_screen, args=("All Stocks",))
                st.button("Chart Explorer", key="nav_chart", use_container_width=True,
                          on_click=_set_screen, args=("Chart Explorer",))
                st.caption("This repository does not yet implement portfolio or weekly/monthly shortlist screens.")
        with settings_col:
            with _popover(st, "Settings ▾"):
                st.caption("APPEARANCE")
                current_font = st.session_state.get("appearance_font", "Inter")
                if current_font not in ui.FONTS:
                    current_font = "Inter"
                font_choice = st.selectbox("Font", list(ui.FONTS), index=list(ui.FONTS).index(current_font),
                                           key="nav_appearance_font")
                density_choice = st.radio(
                    "Table density", ["Comfortable", "Compact"], horizontal=True,
                    index=0 if st.session_state.get("appearance_density", "Comfortable") == "Comfortable" else 1,
                    key="nav_appearance_density",
                )
                # Synchronize native app appearance widget state before it renders.
                st.session_state["appearance_font"] = font_choice
                st.session_state["appearance_density"] = density_choice
                st.caption("Use Filters below the navigation for universe and scan conditions.")


_original_inject_css = ui.inject_css


def _inject_redesigned_css(font: str, hide_sidebar: bool = False) -> None:
    _original_inject_css(font, hide_sidebar=hide_sidebar)
    st.markdown(_REDESIGN_CSS, unsafe_allow_html=True)


ui.inject_css = _inject_redesigned_css
ui.brand = _redesigned_brand

# Execute the original entry point on each Streamlit rerun. A regular import
# runs only once because Python caches imported modules.
runpy.run_path(str(Path(__file__).with_name("app.py")), run_name="__main__")
