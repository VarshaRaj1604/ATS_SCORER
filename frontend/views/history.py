import json
import requests
import streamlit as st

from services import api_client
from components.dashboard import display_results_dashboard


def _show_backend_error(exc: Exception) -> None:
    if isinstance(exc, requests.ConnectionError):
        st.error("Could not reach the backend. Is it running on port 8000?")
    elif isinstance(exc, requests.HTTPError) and exc.response is not None:
        st.error(
            f"Backend returned {exc.response.status_code}: "
            f"{exc.response.text}"
        )
    else:
        st.error(f"Unexpected error: {exc}")


def render() -> None:
    st.title("📊 Analysis History")
    st.markdown("Past analyses saved against your account.")

    access_token = st.session_state.get("access_token")

    if not access_token:
        st.warning("Please sign in to view your history.")
        return

    try:
        history = api_client.get_history(access_token)
    except requests.RequestException as exc:
        _show_backend_error(exc)
        return

    if not history:
        st.info("No analyses found. Analyze a resume first.")
        return

    st.markdown(f"**Total analyses:** {len(history)}")
    st.markdown("---")

    for idx, entry in enumerate(history):

        filename = entry.get("filename", "Resume")
        analysis = entry.get("analysis_result") or {}

        if isinstance(analysis, str):
            try:
                analysis = json.loads(analysis)
            except json.JSONDecodeError:
                analysis = {}

        # Handle nested analysis response if present.
        if isinstance(analysis, dict) and isinstance(
            analysis.get("analysis_result"), dict
        ):
            analysis = analysis["analysis_result"]

        ats_score = entry.get(
            "ats_score",
            analysis.get("ATS_score", analysis.get("ats_score", 0))
        )

        try:
            ats_score = float(ats_score or 0)
        except (TypeError, ValueError):
            ats_score = 0

        created_at = entry.get("created_at", "")

        with st.expander(
            f"📄 {filename} — Score: {ats_score:.0f}/100 — {created_at}"
        ):
            if analysis:
                display_results_dashboard(analysis)
            else:
                st.warning("Complete analysis details are unavailable.")

            st.markdown("---")

            entry_id = entry.get("id")
                        # Generate and download PDF
            if entry_id:
                pdf_key = f"history_pdf_{entry_id}"

                if st.button(
                    "📄 Generate PDF",
                    key=f"generate_pdf_{idx}"
                ):
                    try:
                        with st.spinner("Generating PDF..."):
                            pdf_bytes = api_client.get_history_pdf(
                                str(entry_id),
                                access_token
                            )

                        st.session_state[pdf_key] = pdf_bytes
                        st.success("PDF generated successfully!")

                    except requests.RequestException as exc:
                        _show_backend_error(exc)

                if pdf_key in st.session_state:
                    st.download_button(
                        "⬇️ Download PDF",
                        data=st.session_state[pdf_key],
                        file_name=f"ATS_Report_{idx}.pdf",
                        mime="application/pdf",
                        key=f"download_pdf_{idx}"
                    )

            if entry_id and st.button(
                "🗑️ Delete Analysis",
                key=f"delete_{idx}"
            ):
                try:
                    api_client.delete_history_entry(
                        str(entry_id),
                        access_token
                    )
                    st.success("Analysis deleted successfully.")
                    st.rerun()

                except requests.RequestException as exc:
                    _show_backend_error(exc)