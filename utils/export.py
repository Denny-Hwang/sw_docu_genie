"""Export and clipboard utilities."""
import streamlit as st
import json


def render_copy_button(text: str, button_label: str = "Copy to Clipboard"):
    """Render a copy-to-clipboard button using Streamlit's built-in clipboard JS."""
    escaped = json.dumps(text)
    copy_js = f"""
    <style>
    .copy-btn {{
        background-color: #4CAF50;
        color: white;
        padding: 8px 20px;
        border: none;
        border-radius: 6px;
        cursor: pointer;
        font-size: 14px;
        font-weight: 500;
        transition: all 0.2s;
    }}
    .copy-btn:hover {{
        background-color: #45a049;
        transform: translateY(-1px);
    }}
    .copy-btn:active {{
        transform: translateY(0);
    }}
    .copy-success {{
        color: #4CAF50;
        font-size: 13px;
        margin-left: 10px;
        opacity: 0;
        transition: opacity 0.3s;
    }}
    </style>
    <div style="display:flex;align-items:center;gap:8px;">
        <button class="copy-btn" onclick="
            navigator.clipboard.writeText({escaped}).then(function() {{
                document.getElementById('copy-status').style.opacity='1';
                setTimeout(function(){{document.getElementById('copy-status').style.opacity='0';}}, 2000);
            }});
        ">{button_label}</button>
        <span id="copy-status" class="copy-success">Copied!</span>
    </div>
    """
    st.components.v1.html(copy_js, height=50)


def render_download_button(content: str, filename: str, label: str = "Download Markdown"):
    """Render a download button for the document."""
    st.download_button(
        label=label,
        data=content,
        file_name=filename,
        mime="text/markdown",
    )


def render_mermaid(mermaid_code: str, height: int = 400):
    """Render a Mermaid diagram using the Mermaid JS library."""
    html = f"""
    <div style="background: white; padding: 16px; border-radius: 8px; overflow: auto;">
        <pre class="mermaid" style="text-align: center;">
{mermaid_code}
        </pre>
    </div>
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
        mermaid.initialize({{ startOnLoad: true, theme: 'default' }});
    </script>
    """
    st.components.v1.html(html, height=height, scrolling=True)


def render_section_copy_button(text: str, key: str):
    """Small inline copy button for individual sections."""
    escaped = json.dumps(text)
    copy_js = f"""
    <button style="
        background: #f0f0f0; border: 1px solid #ddd; border-radius: 4px;
        padding: 4px 10px; cursor: pointer; font-size: 12px; color: #555;
    " onclick="
        navigator.clipboard.writeText({escaped}).then(function() {{
            document.getElementById('sec-{key}').innerText='Copied!';
            setTimeout(function(){{document.getElementById('sec-{key}').innerText='Copy';}}, 1500);
        }});
    "><span id="sec-{key}">Copy</span></button>
    """
    st.components.v1.html(copy_js, height=35)
