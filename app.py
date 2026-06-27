import streamlit as st

from agents import research


st.set_page_config(page_title="AI Research Assistant")

st.title("🔍 AI Research Assistant")

topic = st.text_input("Enter a research topic")

if st.button("Start Research"):

    if topic:

        with st.spinner("Researching..."):

            report, trace = research(topic)

        st.subheader("Agent Trace")

        for item in trace:

            st.write("✅", item)

        st.subheader("Final Report")

        st.markdown(report)

        st.download_button(
            label="Download Markdown",
            data=report,
            file_name="report.md",
            mime="text/markdown",
        )