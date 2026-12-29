# style.py
# -----------------------------------------------------------------
# This file holds ALL the design decisions for the app:
# colors, fonts, and page layout settings.
# Keeping this separate means we can change how the app LOOKS
# without touching any of the data or logic code.
# -----------------------------------------------------------------

import streamlit as st

# ---- Brand colors used across every page ----
COLOR_PRIMARY = "#2E5EAA"      # main blue (headers, buttons)
COLOR_DARK = "#1F3864"         # dark navy (titles)
COLOR_HIGH_RISK = "#A6423D"    # red
COLOR_MEDIUM_RISK = "#B5822A"  # amber
COLOR_LOW_RISK = "#3D7A5C"     # green
COLOR_BACKGROUND = "#F5F7FA"   # light grey page background
COLOR_TEXT = "#222222"

# A simple lookup so every page uses the same color for the same risk level
RISK_COLORS = {
    "Low": COLOR_LOW_RISK,
    "Medium": COLOR_MEDIUM_RISK,
    "High": COLOR_HIGH_RISK,
}


def set_page_config(page_title):
    """
    Sets the browser tab title, icon, and page width.
    Call this once at the top of every page file.
    """
    st.set_page_config(
        page_title=page_title,
        page_icon="🌎",
        layout="wide",
    )


def apply_custom_style():
    """
    Injects a small amount of custom CSS so the app has a
    consistent, clean look across every page.
    This is the ONLY place CSS lives in the whole project.
    """
    custom_css = f"""
        <style>
            /* Page background */
            .stApp {{
                background-color: {COLOR_BACKGROUND};
            }}

            /* Main titles */
            h1 {{
                color: {COLOR_DARK};
            }}

            /* Section headers */
            h2, h3 {{
                color: {COLOR_PRIMARY};
            }}

            /* Sidebar background */
            section[data-testid="stSidebar"] {{
                background-color: #FFFFFF;
                border-right: 1px solid #E0E0E0;
            }}
        </style>
    """
    st.markdown(custom_css, unsafe_allow_html=True)


def show_footer():
    """
    A simple footer shown at the bottom of every page,
    so every page has consistent branding.
    """
    st.markdown("---")
    st.caption(
        "Climate Risk Analyzer  •  Built with Python & Streamlit"
    )
