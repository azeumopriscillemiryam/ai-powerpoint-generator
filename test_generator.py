
from io import BytesIO

from pptx import Presentation
import pytest

from main import generate_presentation
from agents.summarization_agent import SummarizationAgent


NOTES = """
== Definition ==
Machine learning uses statistical methods to identify
patterns and relationships within datasets.
Supervised learning algorithms estimate predictions
using labeled examples collected during observation.
Unsupervised methods discover hidden structures
without predefined categories or target variables.

== Applications ==
Financial institutions use predictive models to
estimate credit risk and detect unusual transactions.
Healthcare researchers analyze medical images to
support the identification of relevant clinical findings.
Retail recommendation systems personalize product
suggestions using historical customer interaction data.

== Evaluation ==
Cross-validation estimates how consistently a model
performs across different subsets of available data.
Precision and recall measure different aspects of
classification performance on positive examples.
Model interpretability helps researchers understand
which variables contribute to individual predictions.
"""


def make_presentation(theme="Corporate"):

    return generate_presentation(
        topic="Machine Learning",
        num_slides=6,
        theme=theme,
        research_notes=NOTES
    )


def test_sentence_extraction():

    agent = SummarizationAgent()

    sentences = agent.extract_sentences(
        "Machine learning can identify useful patterns "
        "in large collections of structured data."
    )

    assert len(sentences) == 1


def test_presentation_generation():

    data, plan = make_presentation()

    assert len(data) > 0
    assert len(plan["sections"]) == 3


def test_valid_powerpoint_file():

    data, _ = make_presentation()

    presentation = Presentation(BytesIO(data))

    assert len(presentation.slides) == 6


def test_all_themes():

    for theme in ["Corporate", "Academic", "Modern"]:

        data, _ = make_presentation(theme)

        presentation = Presentation(BytesIO(data))

        assert len(presentation.slides) == 6


def test_invalid_topic():

    with pytest.raises(ValueError):

        generate_presentation(
            "",
            research_notes=NOTES
        )


def test_reference_in_slide():

    data, _ = make_presentation()

    presentation = Presentation(BytesIO(data))

    texts = [
        shape.text
        for shape in presentation.slides[-1].shapes
        if shape.has_text_frame
    ]

    assert any(
        "References" in text for text in texts
    )


def test_no_duplicate_content():

    _, plan = make_presentation()

    bullets = [
        bullet
        for slide in plan["sections"]
        for bullet in slide["bullets"]
    ]

    assert len(bullets) == len(set(bullets))
