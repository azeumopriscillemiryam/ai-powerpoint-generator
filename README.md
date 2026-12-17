
# SlideGenius AI

## Intelligent AI-Based PowerPoint Generator

AI Internship - Week 4

Intelligent Agents, Speech AI & Capstone Systems

## Project Overview

SlideGenius AI is an automated presentation
generation system using Natural Language
Processing, information retrieval, graph-based
text summarization and document automation.

The system transforms a user-provided topic
into a structured Microsoft PowerPoint
presentation.

## Objectives

- Collect research information automatically.
- Process and normalize textual information.
- Extract relevant sentences using NLP.
- Organize information into structured slides.
- Generate customizable PowerPoint presentations.
- Provide references to research sources.

## Architecture

User Prompt
    -> Research Agent
    -> NLP Processing
    -> Summarization Agent
    -> Slide Planning Agent
    -> PowerPoint Generator
    -> Downloadable Presentation

## AI and NLP Methodology

- Information Retrieval
- TF-IDF Vectorization
- Cosine Similarity
- TextRank
- Graph-based sentence ranking
- Extractive Text Summarization

The system combines normalized TextRank
centrality and thematic relevance to rank
sentences.

Sentence score:

    Score = 0.60 * Centrality
            + 0.40 * Relevance

These weights are heuristic parameters.

## Features

- Automated research using Wikipedia
- Optional user-provided research notes
- English and French language support
- Customizable number of slides
- Three presentation themes
- Automatic content organization
- Research references
- Interactive Streamlit application
- Downloadable PowerPoint files

## Installation

    pip install -r requirements.txt

## Generate a Presentation

    python main.py

## Launch the Web Application

    streamlit run app.py

## Run Automated Tests

    python -m pytest -v

## Technologies

- Python
- NumPy
- Scikit-learn
- NetworkX
- Requests
- Python-pptx
- Streamlit
- Pytest
- GitHub Codespaces

## Research Attribution

Wikipedia content is attributed to its
respective source pages and contributors.
Source links are included in presentations.
Wikipedia text is subject to CC BY-SA
licensing conditions.

## Limitations

The system uses extractive summarization
rather than a generative language model.

Research quality depends on available sources.

The system does not independently verify
the factual accuracy of source content.

Generated presentations require human review.

The sentence ranking coefficients have not
been statistically optimized.

## Future Improvements

- Transformer-based summarization
- Semantic embeddings
- Research quality evaluation
- Automated graphical illustration
- Additional academic data sources
- Hyperparameter optimization

## Conclusion

This project demonstrates the integration
of statistical text modeling, Natural Language
Processing, intelligent agent coordination
and automated document generation.

## Author

AZEUMO DONGMO PRISCILLE MIRYAM

Data Science & Statistical Modeling
