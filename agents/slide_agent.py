
import re
import textwrap

from agents.summarization_agent import (
    SummarizationAgent
)


class SlideAgent:

    def __init__(self, language="en"):

        self.language = language
        self.summarizer = SummarizationAgent(language)

    def build_plan(self, topic, sources, num_slides=8):

        if not 6 <= num_slides <= 12:
            raise ValueError(
                "Choose between 6 and 12 slides."
            )

        candidates = []

        overview = (
            "Overview"
            if self.language == "en"
            else "Présentation générale"
        )

        # Reserve slides for title, conclusion
        # and references
        body_count = num_slides - 3

        for source_id, source in enumerate(sources, 1):

            sections = re.split(
                r"(?m)^={2,6}[ \t]*(.*?)[ \t]*={2,6}[ \t]*$",
                source["text"]
            )

            content = [(overview, sections[0])]

            content.extend(
                zip(sections[1::2], sections[2::2])
            )

            for section_id, (heading, text) in enumerate(
                content
            ):

                if heading.lower().strip() in {
                    "references", "external links",
                    "see also", "bibliography",
                    "notes", "références",
                    "liens externes", "voir aussi"
                }:
                    continue

                sentences = (
                    self.summarizer.extract_sentences(text)
                )

                # Process small groups of sentences
                for start in range(0, len(sentences), 6):

                    group = sentences[start:start + 6]

                    if len(group) < 2:
                        continue

                    bullets, relevance = (
                        self.summarizer.summarize(
                            group, topic, top_n=3
                        )
                    )

                    if len(bullets) < 2:
                        continue

                    title = (
                        f"{source['title']}: {heading}"
                    )

                    candidates.append({
                        "title": textwrap.shorten(
                            title,
                            width=85,
                            placeholder="..."
                        ),
                        "bullets": bullets,
                        "source_id": source_id,
                        "order": (section_id, start),
                        "score": relevance
                    })

        candidates.sort(
            key=lambda x: x["score"],
            reverse=True
        )

        selected = []
        used_sentences = set()

        for candidate in candidates:

            key_sentences = {
                sentence.lower()
                for sentence in candidate["bullets"]
            }

            if key_sentences & used_sentences:
                continue

            selected.append(candidate)
            used_sentences.update(key_sentences)

            if len(selected) == body_count:
                break

        if len(selected) < body_count:
            raise ValueError(
                "Not enough research content. "
                "Choose fewer slides or provide "
                "more research notes."
            )

        selected.sort(
            key=lambda x: (
                x["source_id"],
                x["order"]
            )
        )

        # Distinguish slides with repeated titles
        titles = {}

        for slide in selected:

            original = slide["title"]

            titles[original] = titles.get(original, 0) + 1

            if titles[original] > 1:
                slide["title"] = (
                    f"{original} ({titles[original]})"
                )

        # Choose key takeaways from selected content
        conclusion = []

        strongest = sorted(
            selected,
            key=lambda x: x["score"],
            reverse=True
        )

        for slide in strongest[:3]:

            conclusion.append({
                "text": slide["bullets"][0],
                "source_id": slide["source_id"]
            })

        return {
            "topic": topic,
            "language": self.language,
            "sections": selected,
            "conclusion": conclusion,
            "sources": sources
        }
