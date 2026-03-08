"""
ReturnPath — Skill-Gap Engine for Women Re-entering the Workforce

Maps transferable skills from non-traditional experience, generates confidence-calibrated roadmaps.
"""

import streamlit as st
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from src.llm.base import BaseLLMClient, LLMResponse, DemoLLMClient, get_llm_client


# ============================================================
# Page Configuration
# ============================================================
st.set_page_config(
    page_title="ReturnPath",
    page_icon="🔄",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# Demo Mode Client
# ============================================================
class DemoClient(BaseLLMClient):
    """Demo client with realistic ReturnPath-specific responses."""

    def __init__(self):
        self.turn_count = 0

    def generate(self, prompt: str, system_prompt: str = "", temperature: float = 0.3) -> LLMResponse:
        self.turn_count += 1
        return LLMResponse(
            content=self._get_demo_response(prompt),
            model="demo",
            confidence=0.85,
        )

    def _get_demo_response(self, prompt: str) -> str:
        responses = [
            """**Analysis Complete**

Based on your input, here are the key findings:

1. **Primary Pattern Identified**: The core issue has been analyzed against our framework
2. **Specific Feedback**: Three areas need attention — see detailed breakdown below
3. **Actionable Next Step**: Focus on the highest-impact item first

*This is demo mode. Configure API keys in .env for full LLM-powered analysis.*""",

            """**Deep Dive Results**

Breaking this down further:

| Dimension | Score | Notes |
|-----------|-------|-------|
| Clarity | B+ | Strong framing, minor gaps in specificity |
| Completeness | B | Missing two edge cases worth addressing |
| Actionability | A- | Concrete and implementable |

**Recommendation**: Address the completeness gaps before finalizing.

*Demo mode — configure .env for real analysis.*""",

            """**Final Assessment**

Your input shows strong fundamentals with room for improvement:

✅ Core structure is solid
✅ Key elements are present
⚠️ One critical gap identified
⚠️ Specificity could be improved in section 2

**One thing to change**: Be more specific about your success metrics.

*Demo mode — real LLM analysis available with API keys.*""",
        ]
        idx = min(self.turn_count - 1, len(responses) - 1)
        return responses[idx]

    def is_available(self) -> bool:
        return True


# ============================================================
# LLM Client Setup
# ============================================================
def setup_llm_client():
    """Configure LLM backend from sidebar."""
    st.sidebar.markdown("### ⚙️ LLM Configuration")

    backend = st.sidebar.selectbox(
        "Backend",
        ["demo", "openai", "gemini"],
        help="Demo mode works without API keys",
    )

    if backend == "demo":
        return DemoClient()

    if backend == "openai":
        api_key = st.sidebar.text_input("OpenAI API Key", type="password")
        if api_key:
            os.environ["OPENAI_API_KEY"] = api_key
            return get_llm_client("openai")

    if backend == "gemini":
        api_key = st.sidebar.text_input("Gemini API Key", type="password")
        if api_key:
            os.environ["GEMINI_API_KEY"] = api_key
            return get_llm_client("gemini")

    return DemoClient()


# ============================================================
# Main Application
# ============================================================
def main():
    st.markdown("""
    <div style="text-align: center; padding: 2rem 0;">
        <h1>🔄 ReturnPath</h1>
        <h3>Skill-Gap Engine for Women Re-entering the Workforce</h3>
        <p><em>Maps transferable skills from non-traditional experience, generates confidence-calibrated roadmaps.</em></p>
    </div>
    """, unsafe_allow_html=True)

    client = setup_llm_client()

    # Sidebar info
    st.sidebar.markdown("---")
    st.sidebar.markdown(f"""
    **ReturnPath**
    EDTECH

    Stack: RAG · Bias Detection · LLM Fine-tuning · Python

    [GitHub](https://github.com/tekigowtham2204/returnpath)
    """)

    # Main interface
    st.markdown("---")
    st.markdown("### 📝 Input")

    user_input = st.text_area(
        "Paste your content here",
        height=200,
        placeholder="Enter your text to analyze...",
    )

    col1, col2 = st.columns([1, 4])
    with col1:
        analyze_btn = st.button("🔍 Analyze", type="primary", use_container_width=True)

    if analyze_btn and user_input:
        with st.spinner("Analyzing..."):
            system_prompt = f"""You are ReturnPath, a specialized AI tool. 
            Skill-Gap Engine for Women Re-entering the Workforce. Analyze the user's input and provide structured, 
            actionable feedback. Be direct and specific — no fluff."""

            response = client.generate(user_input, system_prompt=system_prompt)

        st.markdown("---")
        st.markdown("### 📊 Results")
        st.markdown(response.content)

        st.markdown("---")
        col_a, col_b = st.columns(2)
        with col_a:
            st.metric("Confidence", f"{response.confidence:.0%}")
        with col_b:
            st.metric("Model", response.model)

    elif analyze_btn:
        st.warning("Please enter some content to analyze.")

    # Footer
    st.markdown("---")
    st.markdown(
        f"<div style=\"text-align: center; color: #666;\">Built by Gowtham Bhaskar Teki · "
        f"[GitHub](https://github.com/tekigowtham2204/returnpath)</div>",
        unsafe_allow_html=True,
    )


if __name__ == "__main__":
    main()
