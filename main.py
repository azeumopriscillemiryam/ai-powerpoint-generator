
import re

from pathlib import Path

from agents.research_agent import ResearchAgent
from agents.slide_agent import SlideAgent
from presentation_generator import PowerPointGenerator


def generate_presentation(
    topic,
    num_slides=8,
    theme="Corporate",
    language="en",
    research_notes=""
):

    topic = topic.strip()

    if not topic or len(topic) > 100:
        raise ValueError(
            "Enter a topic of 1 to 100 characters."
        )

    # Research from user-provided notes
    # or automatic Wikipedia search

    if research_notes.strip():

        sources = [{
            "title": "User research notes",
            "text": research_notes.strip(),
            "url": None,
            "origin": "User-provided content"
        }]

    else:

        researcher = ResearchAgent(language)
        sources = researcher.research(topic)

    planner = SlideAgent(language)

    plan = planner.build_plan(
        topic,
        sources,
        num_slides
    )

    generator = PowerPointGenerator(theme)

    pptx_bytes = generator.generate(plan)

    return pptx_bytes, plan


def safe_filename(topic):

    name = re.sub(
        r"[^a-zA-Z0-9_-]+",
        "_",
        topic
    ).strip("_")

    return (name or "presentation")[:80] + ".pptx"


if __name__ == "__main__":

    topic = input("Enter presentation topic: ")

    pptx_bytes, plan = generate_presentation(
        topic,
        num_slides=8,
        theme="Corporate",
        language="en"
    )

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    path = output_dir / safe_filename(topic)

    path.write_bytes(pptx_bytes)

    print("\n===== GENERATION COMPLETED =====")

    print("Topic:", topic)
    print("Sources:", len(plan["sources"]))
    print("Slides:", len(plan["sections"]) + 3)
    print("PowerPoint:", path)
