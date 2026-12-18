import sys
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from streamlit import runtime
from streamlit.web import cli as streamlit_cli

EDITOR_HTML_PATH = Path(__file__).parent / "editor.html"
EDITOR_FALLBACK_HEIGHT = 900
FULL_VIEWPORT_CSS = """
<style>
header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] { display: none !important; }
.block-container { padding: 0 !important; max-width: none !important; }
iframe { position: fixed; inset: 0; width: 100vw !important; height: 100vh !important; border: 0; }
</style>
"""


class EditorPage:
    def __init__(self, html_path: Path):
        self.html_path = html_path

    def render(self) -> None:
        st.set_page_config(page_title="Draftini", layout="wide", initial_sidebar_state="collapsed")
        st.markdown(FULL_VIEWPORT_CSS, unsafe_allow_html=True)
        components.html(self.html_path.read_text(encoding="utf-8"), height=EDITOR_FALLBACK_HEIGHT)


if __name__ == "__main__":
    if runtime.exists():
        EditorPage(EDITOR_HTML_PATH).render()
    else:
        sys.argv = ["streamlit", "run", __file__]
        sys.exit(streamlit_cli.main())
