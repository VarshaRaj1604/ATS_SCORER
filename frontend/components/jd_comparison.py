from typing import Any, Dict, Optional

import streamlit as st


def display_jd_comparison(jd_comparison: Optional[Dict[str, Any]]) -> None:
    if not jd_comparison:
        return

    st.markdown("### 🎯 Job Description Match")

    match_pct = float(jd_comparison.get("match_percentage", 0))
    semantic = float(jd_comparison.get("semantic_similarity", 0))

    matched = jd_comparison.get("matched_keywords", []) or []
    missing = jd_comparison.get("missing_keywords", []) or []
    gap = jd_comparison.get("skills_gap", []) or []

    exact = jd_comparison.get("exact_matches", []) or []
    aliases = jd_comparison.get("alias_matches", []) or []
    related = jd_comparison.get("related_matches", []) or []
    missing_skills = jd_comparison.get("missing_skills", []) or []

    # Overall JD comparison
    col1, col2 = st.columns(2)

    with col1:
        st.metric("Match Percentage", f"{match_pct:.0f}%")
        st.progress(min(max(match_pct / 100, 0), 1))

    with col2:
        st.metric("Semantic Similarity", f"{semantic * 100:.0f}%")
        st.progress(min(max(semantic, 0), 1))

    st.markdown("---")

    # Exact matches
    st.markdown("#### ✅ Exact Skill Matches")

    if exact:
        for item in exact:
            st.markdown(
                f"- **{item['jd_skill']}** — "
                f"{item['resume_skill']}"
            )
    else:
        st.info("No exact skill matches found.")

    # Alias matches
    st.markdown("#### 🔄 Alias Matches")

    if aliases:
        for item in aliases:
            st.markdown(
                f"- **{item['jd_skill']}** — "
                f"{item['resume_skill']}"
            )
    else:
        st.info("No alias matches found.")

    # Related skills
    st.markdown("#### 🧠 Related Skills (Suggestions)")

    if related:
        for item in related:
            st.markdown(
                f"- **{item['jd_skill']}** is related to "
                f"**{item['related_resume_skill']}** "
                f"({item['similarity']:.1f}% similarity)"
            )
    else:
        st.info("No related skills detected.")

    # Missing skills
    st.markdown("#### ❌ Missing Skills")

    if missing_skills:
        for skill in missing_skills[:15]:
            st.markdown(f"- {skill}")
    else:
        st.success("No missing skills detected.")

    st.markdown("---")

    # Existing keyword comparison
    left, right = st.columns(2)

    with left:
        st.markdown("**✅ Matched Keywords**")
        st.markdown(
            ", ".join(matched[:15])
            if matched else "_None matched yet_"
        )

    with right:
        st.markdown("**❌ Missing Keywords**")

        if missing:
            for keyword in missing[:10]:
                st.markdown(f"- {keyword}")
        else:
            st.success("All key terms are present.")

    # Existing skills gap
    st.markdown("#### 📊 Additional Skills Gap")

    if gap:
        for skill in gap[:10]:
            st.markdown(f"- {skill}")
    else:
        st.success("No significant skills gap detected.")