"""SW Document Genie - Streamlit-based SW Design Document Generator.

Generates professional SRS, SDD, and TDD documents through interactive interviews.
"""
import streamlit as st
from utils.state import init_session_state, reset_interview, save_to_history
from utils.export import render_copy_button, render_download_button, render_mermaid, render_section_copy_button
from interviews.srs_interview import render_srs_interview, get_step_labels as get_srs_labels
from interviews.sdd_interview import render_sdd_interview, get_step_labels as get_sdd_labels
from interviews.tdd_interview import render_tdd_interview, get_step_labels as get_tdd_labels
from generators.srs_generator import generate_srs
from generators.sdd_generator import generate_sdd
from generators.tdd_generator import generate_tdd

# Page config
st.set_page_config(
    page_title="SW Document Genie",
    page_icon="📋",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Mode definitions
MODE_OPTIONS = {
    "essential": {
        "icon": "🚀",
        "label": "Essential (MVP)",
        "short": "Essential",
        "desc": "핵심만 빠르게. 3~4단계의 간단한 인터뷰로 MVP 수준의 문서를 생성합니다. "
                "프로토타이핑이나 빠른 문서화가 필요할 때 적합합니다.",
    },
    "standard": {
        "icon": "📋",
        "label": "Standard",
        "short": "Standard",
        "desc": "균형 잡힌 문서. 8~9단계의 표준 인터뷰로 대부분의 프로젝트에 적합합니다. "
                "주요 섹션을 빠짐없이 다루면서도 적절한 수준의 상세도를 유지합니다.",
    },
    "professional": {
        "icon": "🔬",
        "label": "Professional",
        "short": "Professional",
        "desc": "전문가 수준 문서. 추가 심화 질문으로 기업급 품질의 문서를 생성합니다. "
                "아키텍처 결정 기록(ADR), SLA 정의, 컴플라이언스 요구사항 등 "
                "Microsoft 개발자 수준의 상세한 SW 설계 문서를 작성할 수 있습니다.",
    },
}

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1976D2;
        margin-bottom: 0;
    }
    .sub-header {
        font-size: 1rem;
        color: #666;
        margin-top: 0;
    }
    .doc-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 24px;
        border-radius: 12px;
        color: white;
        text-align: center;
        cursor: pointer;
        transition: transform 0.2s;
        min-height: 200px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .doc-card:hover {
        transform: translateY(-4px);
    }
    .doc-card-srs {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
    }
    .doc-card-sdd {
        background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
    }
    .doc-card-tdd {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
    }
    .doc-card h3 {
        margin: 0;
        font-size: 1.5rem;
    }
    .doc-card p {
        margin: 8px 0 0 0;
        font-size: 0.9rem;
        opacity: 0.9;
    }
    .stButton > button {
        border-radius: 8px;
        font-weight: 500;
    }
    div[data-testid="stExpander"] {
        border: 1px solid #e0e0e0;
        border-radius: 8px;
    }
    .mode-card {
        padding: 12px 16px;
        border-radius: 8px;
        border: 2px solid #e0e0e0;
        text-align: center;
        min-height: 80px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    .mode-card-selected {
        border-color: #1976D2;
        background-color: #e3f2fd;
    }
</style>
""", unsafe_allow_html=True)

# Initialize state
init_session_state()


def render_home():
    """Render the home page with mode selector and document type selection."""
    st.markdown('<p class="main-header">SW Document Genie</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">Interactive interview-based SW design document generator. '
        'Create professional SRS, SDD, and TDD documents through guided conversations.</p>',
        unsafe_allow_html=True,
    )

    st.divider()

    # --- Mode Selector ---
    st.markdown("### Detail Level")
    st.caption("문서의 상세 수준을 선택하세요. 모드에 따라 인터뷰 단계 수와 질문 깊이가 달라집니다.")

    current_mode = st.session_state.detail_mode
    mode_cols = st.columns(3)

    for i, (mode_key, mode_info) in enumerate(MODE_OPTIONS.items()):
        with mode_cols[i]:
            is_selected = current_mode == mode_key
            btn_type = "primary" if is_selected else "secondary"
            label = f"{mode_info['icon']} {mode_info['label']}"
            if st.button(label, key=f"mode_{mode_key}", type=btn_type, use_container_width=True):
                st.session_state.detail_mode = mode_key
                st.rerun()

    st.info(MODE_OPTIONS[current_mode]["desc"])

    st.divider()

    # --- Document Type Selection ---
    st.markdown("### Select Document Type")
    st.caption("생성할 문서 유형을 선택하세요. 각 문서는 단계별 인터뷰를 통해 생성됩니다.")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="doc-card doc-card-srs">
            <h3>📄 SRS</h3>
            <p>Software Requirements Specification</p>
            <p style="font-size:0.8rem;margin-top:12px;">Define WHAT the system should do.<br/>Requirements, use cases, interfaces.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start SRS Interview", key="btn_srs", use_container_width=True):
            st.session_state.doc_type = "SRS"
            st.session_state.current_page = "interview"
            reset_interview()
            st.rerun()

    with col2:
        st.markdown("""
        <div class="doc-card doc-card-sdd">
            <h3>🏗️ SDD</h3>
            <p>Software Design Document</p>
            <p style="font-size:0.8rem;margin-top:12px;">Define HOW the system is built.<br/>Architecture, classes, APIs, diagrams.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start SDD Interview", key="btn_sdd", use_container_width=True):
            st.session_state.doc_type = "SDD"
            st.session_state.current_page = "interview"
            reset_interview()
            st.rerun()

    with col3:
        st.markdown("""
        <div class="doc-card doc-card-tdd">
            <h3>🧪 TDD</h3>
            <p>Test Design Document</p>
            <p style="font-size:0.8rem;margin-top:12px;">Define HOW to test the system.<br/>Test strategy, cases, environments.</p>
        </div>
        """, unsafe_allow_html=True)
        if st.button("Start TDD Interview", key="btn_tdd", use_container_width=True):
            st.session_state.doc_type = "TDD"
            st.session_state.current_page = "interview"
            reset_interview()
            st.rerun()

    st.divider()

    # Document overview
    with st.expander("What is each document?", expanded=False):
        st.markdown("""
**SRS (Software Requirements Specification)**
- Defines the requirements for the software
- Contains: Purpose, scope, functional/non-functional requirements, use cases, data requirements
- Audience: Product owners, developers, QA, stakeholders
- Use when: Starting a new project or feature

**SDD (Software Design Document)**
- Defines the technical design of the software
- Contains: Architecture, components, classes, data design, APIs, sequence flows, deployment
- Audience: Developers, architects, DevOps
- Use when: After requirements are defined, before coding begins

**TDD (Test Design Document)**
- Defines the testing strategy and test cases
- Contains: Test strategy, unit/integration/E2E plans, test cases, acceptance criteria
- Audience: QA engineers, developers, project managers
- Use when: Before or during development to ensure quality

**Recommended workflow:** SRS → SDD → TDD
        """)

    # History section
    if st.session_state.doc_history:
        st.markdown("### Document History")
        for i, entry in enumerate(reversed(st.session_state.doc_history)):
            with st.expander(f"{entry['doc_type']} - {entry['timestamp']}"):
                st.code(entry["content"][:500] + "..." if len(entry["content"]) > 500 else entry["content"])
                render_download_button(
                    entry["content"],
                    f"{entry['doc_type']}_{entry['timestamp'].replace(' ', '_').replace(':', '-')}.md",
                    f"Download {entry['doc_type']}",
                )


def render_interview():
    """Render the interview page based on selected document type."""
    doc_type = st.session_state.doc_type

    if doc_type == "SRS":
        render_srs_interview()
    elif doc_type == "SDD":
        render_sdd_interview()
    elif doc_type == "TDD":
        render_tdd_interview()
    else:
        st.error("Invalid document type selected.")
        if st.button("Back to Home"):
            st.session_state.current_page = "home"
            st.rerun()


def render_document_view():
    """Render the generated document with export options."""
    doc_type = st.session_state.doc_type
    data = st.session_state.interview_data

    # Generate document
    if st.session_state.generated_doc is None:
        with st.spinner(f"Generating {doc_type} document..."):
            if doc_type == "SRS":
                st.session_state.generated_doc = generate_srs(data)
            elif doc_type == "SDD":
                st.session_state.generated_doc = generate_sdd(data)
            elif doc_type == "TDD":
                st.session_state.generated_doc = generate_tdd(data)

        # Save to history
        save_to_history(doc_type, st.session_state.generated_doc, data)

    doc_content = st.session_state.generated_doc

    # Header with actions
    col_title, col_actions = st.columns([2, 1])
    with col_title:
        st.markdown(f"### Generated {doc_type} Document")
    with col_actions:
        subcol1, subcol2, subcol3 = st.columns(3)
        with subcol1:
            render_download_button(
                doc_content,
                f"{doc_type}_document.md",
                "Download MD",
            )
        with subcol2:
            if st.button("Edit Answers", key="edit_answers"):
                st.session_state.interview_complete = False
                st.session_state.generated_doc = None
                st.rerun()
        with subcol3:
            if st.button("New Document", key="new_doc"):
                st.session_state.current_page = "home"
                reset_interview()
                st.rerun()

    st.divider()

    # Display mode selection
    view_mode = st.radio(
        "View Mode",
        options=["Rendered Preview", "Raw Markdown", "Split View"],
        horizontal=True,
        key="view_mode",
    )

    if view_mode == "Rendered Preview":
        render_copy_button(doc_content, "Copy Full Document")
        st.divider()
        _render_document_with_mermaid(doc_content)

    elif view_mode == "Raw Markdown":
        render_copy_button(doc_content, "Copy Full Document")
        st.divider()
        st.code(doc_content, language="markdown")

    elif view_mode == "Split View":
        render_copy_button(doc_content, "Copy Full Document")
        st.divider()
        left, right = st.columns(2)
        with left:
            st.markdown("**Raw Markdown**")
            st.code(doc_content, language="markdown", line_numbers=True)
        with right:
            st.markdown("**Rendered Preview**")
            _render_document_with_mermaid(doc_content)

    # Section-by-section copy
    st.divider()
    st.markdown("### Copy Individual Sections")
    sections = _split_into_sections(doc_content)
    for i, (title, content) in enumerate(sections):
        with st.expander(title):
            st.markdown(content)
            render_section_copy_button(f"## {title}\n\n{content}", f"sec_{i}")


def _render_document_with_mermaid(doc_content: str):
    """Render document with Mermaid diagrams handled separately."""
    parts = doc_content.split("```mermaid")

    for i, part in enumerate(parts):
        if i == 0:
            st.markdown(part)
        else:
            mermaid_end = part.find("```")
            if mermaid_end != -1:
                mermaid_code = part[:mermaid_end].strip()
                remaining = part[mermaid_end + 3:]
                render_mermaid(mermaid_code)
                if remaining.strip():
                    st.markdown(remaining)
            else:
                st.markdown(part)


def _split_into_sections(doc_content: str) -> list:
    """Split document into sections by ## headers."""
    sections = []
    current_title = ""
    current_content = []

    for line in doc_content.splitlines():
        if line.startswith("## ") and not line.startswith("## Table"):
            if current_title:
                sections.append((current_title, "\n".join(current_content)))
            current_title = line.lstrip("# ").strip()
            current_content = []
        else:
            current_content.append(line)

    if current_title:
        sections.append((current_title, "\n".join(current_content)))

    return sections


def render_sidebar():
    """Render the sidebar with navigation and info."""
    with st.sidebar:
        st.markdown("## SW Document Genie")
        st.caption("v1.0 - Interactive Document Generator")

        # Home button - only when NOT on home page
        if st.session_state.current_page != "home" or st.session_state.interview_complete:
            st.divider()
            if st.button("🏠 Home", key="nav_home", use_container_width=True):
                st.session_state.current_page = "home"
                reset_interview()
                st.rerun()

        # Current interview status
        if st.session_state.doc_type and (
            st.session_state.current_page == "interview" or st.session_state.interview_complete
        ):
            st.divider()
            mode_info = MODE_OPTIONS.get(st.session_state.detail_mode, MODE_OPTIONS["standard"])
            st.markdown(f"**Document:** {st.session_state.doc_type}")
            st.markdown(f"**Mode:** {mode_info['icon']} {mode_info['short']}")

            if not st.session_state.interview_complete:
                doc_type = st.session_state.doc_type
                if doc_type == "SRS":
                    steps = get_srs_labels()
                elif doc_type == "SDD":
                    steps = get_sdd_labels()
                else:
                    steps = get_tdd_labels()

                current = st.session_state.current_step
                st.progress((current + 1) / len(steps), text=f"Step {current + 1} / {len(steps)}")

                st.markdown("**Steps:**")
                for i, step in enumerate(steps):
                    if i < current:
                        st.markdown(f"  ✅ ~~{step}~~")
                    elif i == current:
                        st.markdown(f"  ▶️ **{step}**")
                    else:
                        st.markdown(f"  ⬜ {step}")

        # How to Use - on home page only
        if st.session_state.current_page == "home" and not st.session_state.interview_complete:
            st.divider()
            with st.expander("How to Use"):
                st.markdown("""
1. **Detail Level** 선택 (Essential / Standard / Professional)
2. **Document Type** 선택 (SRS / SDD / TDD)
3. 각 단계의 인터뷰 질문에 **답변** 입력
4. 최종 단계에서 답변 **리뷰**
5. 문서 **생성** 및 다운로드

**Tips:**
- Essential: 빠른 프로토타이핑에 적합
- Standard: 대부분의 프로젝트에 권장
- Professional: 기업급 상세 문서
- 각 단계의 예시를 참고하세요
- 이전 단계로 돌아가 수정 가능
                """)

        # Document history
        if st.session_state.doc_history:
            st.divider()
            st.markdown("**Recent Documents:**")
            for entry in reversed(st.session_state.doc_history[-5:]):
                st.caption(f"{entry['doc_type']} - {entry['timestamp']}")


# Main routing
render_sidebar()

if st.session_state.interview_complete:
    render_document_view()
elif st.session_state.current_page == "home":
    render_home()
elif st.session_state.current_page == "interview":
    render_interview()
else:
    render_home()
