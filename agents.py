from config import client, MODEL
from tools import search_web, fetch_url, write_section


def research(topic):

    trace = []

    report = ""

    trace.append("Searching the web...")

    search_results = search_web(topic)

    all_text = ""

    for result in search_results:

        trace.append(f"Reading: {result['title']}")

        text = fetch_url(result["url"])

        all_text += text + "\n"

    prompt = f"""
You are a research assistant.

Using the information below, create a report.

Topic:
{topic}

Information:
{all_text}

Write four sections:

1. Overview

2. Key Findings

3. Caveats

4. Sources
"""

    trace.append("Generating report...")

    response = client.models.generate_content(
        model=MODEL,
        contents=prompt,
    )

    report += write_section(
        "Research Report",
        response.text
    )

    trace.append("Finished.")

    return report, trace