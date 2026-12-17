
import streamlit as st

from main import generate_presentation, safe_filename
from themes.themes import THEMES


st.set_page_config(
    page_title="SlideGenius AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 SlideGenius AI")

st.subheader(
    "Intelligent AI Presentation Generator"
)

st.caption(
    "IBM AI Internship | Week 4 | "
    "Data Science, NLP & Intelligent Agents"
)

st.sidebar.header("Presentation Settings")

theme = st.sidebar.selectbox(
    "Select Theme",
    list(THEMES.keys())
)

language = st.sidebar.selectbox(
    "Language",
    ["en", "fr"],
    format_func=lambda value: {
        "en": "English",
        "fr": "French"
    }[value]
)

num_slides = st.sidebar.slider(
    "Number of Slides",
    min_value=6,
    max_value=12,
    value=8
)

st.sidebar.markdown("---")

st.sidebar.subheader("AI Technologies")

st.sidebar.markdown("""
- Information Retrieval
- Natural Language Processing
- TF-IDF
- Cosine Similarity
- TextRank
- Multi-agent Workflow
- Python-PPTX
""")

topic = st.text_input(
    "Enter your presentation topic",
    placeholder="Example: Machine Learning",
    max_chars=100
)

with st.expander("Optional: provide research notes"):

    st.caption(
        "Paste source notes here to generate a "
        "presentation without automatic web research."
    )

    research_notes = st.text_area(
        "Research notes",
        height=180
    )

if st.button(
    "Generate Presentation",
    type="primary"
):

    st.session_state.pop("generated", None)

    if not topic.strip():

        st.warning("Please enter a presentation topic.")

    else:

        try:

            with st.spinner(
                "Researching, summarizing and "
                "generating your presentation..."
            ):

                pptx_bytes, plan = generate_presentation(
                    topic=topic,
                    num_slides=num_slides,
                    theme=theme,
                    language=language,
                    research_notes=research_notes
                )

            st.session_state["generated"] = {
                "file": pptx_bytes,
                "plan": plan,
                "filename": safe_filename(topic)
            }

            st.success(
                "Presentation generated successfully!"
            )

        except Exception as error:

            st.error(f"Generation failed: {error}")

            st.info(
                "Try another topic, fewer slides, "
                "or provide your own research notes."
            )

if "generated" in st.session_state:

    generated = st.session_state["generated"]

    plan = generated["plan"]

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Slides Generated",
        len(plan["sections"]) + 3
    )

    col2.metric(
        "Research Sources",
        len(plan["sources"])
    )

    col3.metric(
        "Language",
        plan["language"].upper()
    )

    st.download_button(
        label="Download PowerPoint Presentation",
        data=generated["file"],
        file_name=generated["filename"],
        mime=(
            "application/vnd.openxmlformats-"
            "officedocument.presentationml.presentation"
        ),
        type="primary"
    )

    tab1, tab2, tab3 = st.tabs([
        "Presentation Preview",
        "Research Sources",
        "Methodology"
    ])

    with tab1:

        st.header(plan["topic"])

        st.markdown("### Content Slides")

        for index, slide in enumerate(
            plan["sections"], 1
        ):

            with st.expander(
                f"Slide {index + 1}: {slide['title']}"
            ):

                for bullet in slide["bullets"]:
                    st.write("•", bullet)

                st.caption(
                    f"Source [{slide['source_id']}]"
                )

        st.markdown("### Key Takeaways")

        for takeaway in plan["conclusion"]:
            st.write("•", takeaway["text"])

    with tab2:

        st.header("Research References")

        for index, source in enumerate(
            plan["sources"], 1
        ):

            st.subheader(
                f"{index}. {source['title']}"
            )

            if source.get("url"):
                st.markdown(
                    f"[Read source]({source['url']})"
                )

            st.caption(source["origin"])

    with tab3:

        st.header("AI Methodology")

        st.markdown("""
        1. Research and information retrieval.
        2. Text cleaning and sentence extraction.
        3. TF-IDF vectorization.
        4. Cosine similarity computation.
        5. TextRank sentence scoring.
        6. Content selection and slide planning.
        7. Automated PowerPoint generation.
        """)

        st.info(
            "This is an extractive NLP system. "
            "Generated presentations should be reviewed "
            "for relevance, accuracy and completeness."
        )

st.divider()

st.caption(
    "SlideGenius AI | Python | NLP | "
    "Intelligent Agents | Streamlit"
)
