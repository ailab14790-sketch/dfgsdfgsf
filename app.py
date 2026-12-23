import streamlit as st

from research_crew import run_research


st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔍",
    layout="wide",
)

st.title("🔍 AI Research Agent")
st.write("Enter a research topic and let AI research it for you.")

if "GEMINI_API_KEY" not in st.secrets:
    st.error("Gemini API key is missing. Add GEMINI_API_KEY in Streamlit Cloud Secrets.")
    st.stop()

topic = st.text_area(
    "Enter your research topic",
    placeholder="Example: Artificial Intelligence in Education",
    height=120,
)

if st.button("Start Research", type="primary"):
    if not topic.strip():
        st.warning("Please enter a research topic.")
    else:
        with st.spinner("AI agent is researching your topic..."):
            try:
                result = run_research(topic)
                st.success("Research completed!")
                st.markdown("## Research Report")
                st.markdown(result)

                st.download_button(
                    label="Download Research Report",
                    data=result,
                    file_name="research_report.md",
                    mime="text/markdown",
                )
            except Exception as error:
                st.error(f"Research failed: {error}")

st.divider()
st.caption("Powered by CrewAI, Google Gemini and DuckDuckGo.")
