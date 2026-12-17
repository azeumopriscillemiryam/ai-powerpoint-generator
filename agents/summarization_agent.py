
import re
import numpy as np
import networkx as nx

from sklearn.feature_extraction.text import (
    TfidfVectorizer
)
from sklearn.metrics.pairwise import cosine_similarity


class SummarizationAgent:

    def __init__(self, language="en"):
        self.language = language

    def extract_sentences(self, text):

        text = re.sub(r"\[[0-9]+\]", "", text)
        text = re.sub(r"\s+", " ", text).strip()

        sentences = re.split(
            r"(?<=[.!?])\s+", text
        )

        unique = list(dict.fromkeys(sentences))

        return [
            sentence.strip()
            for sentence in unique
            if 45 <= len(sentence.strip()) <= 210
        ]

    def summarize(self, sentences, topic, top_n=3):

        if not sentences:
            return [], 0.0

        documents = sentences + [topic]

        vectorizer = TfidfVectorizer(
            stop_words=(
                "english"
                if self.language == "en"
                else None
            )
        )

        try:
            matrix = vectorizer.fit_transform(documents)

        except ValueError:
            return sentences[:top_n], 0.0

        similarity = cosine_similarity(matrix[:-1])

        np.fill_diagonal(similarity, 0)

        graph = nx.from_numpy_array(similarity)

        try:
            ranks = nx.pagerank(
                graph,
                max_iter=200
            )

            centrality = np.array([
                ranks[i] for i in range(len(sentences))
            ])

        except nx.PowerIterationFailedConvergence:

            centrality = np.ones(len(sentences))

        centrality = centrality / max(
            centrality.max(), 1e-9
        )

        relevance = cosine_similarity(
            matrix[:-1],
            matrix[-1]
        ).ravel()

        # Weighted combination of centrality
        # and thematic relevance
        scores = (
            0.60 * centrality
            + 0.40 * relevance
        )

        selected = []

        for index in np.argsort(-scores):

            index = int(index)

            # Avoid highly similar sentences
            if any(
                similarity[index, previous] > 0.75
                for previous in selected
            ):
                continue

            selected.append(index)

            if len(selected) == top_n:
                break

        selected.sort()

        summary = [sentences[i] for i in selected]

        return summary, float(relevance.max())
