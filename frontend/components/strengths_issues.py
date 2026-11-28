from typing import Any, Dict, List
import streamlit as st


def display_strengths(strengths: List[str]) -> None:
    st.markdown("### 💪 Strengths")
    if not strengths:
        st.info("Keep improving your resume to unlock strengths!")
        return
    for item in strengths:
        st.markdown(f"- {item}")


def display_critical_issues(analysis: Dict[str, Any]) -> None:
    critical = analysis.get("critical_issues") or []
    summary = analysis.get("issues_summary") or []

    if critical:
        st.markdown("### 🚨 Critical Issues")
        st.error("These issues should be addressed first.")

        for item in critical:
            st.markdown(f"- {item}")

    else:
        st.success("### ✅ No Critical Issues Found!")
        st.markdown(
            "Your resume doesn't have any urgent issues based on the current analysis."
        )

    extra = [s for s in summary if s not in critical]

    if extra:
        with st.expander("📋 Additional Improvement Suggestions", expanded=False):
            for item in extra:
                st.markdown(f"- {item}")