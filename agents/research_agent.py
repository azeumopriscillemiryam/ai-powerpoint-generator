
import requests


class ResearchAgent:

    def __init__(self, language="en"):
        if language not in ("en", "fr"):
            raise ValueError("Unsupported language")

        self.api_url = (
            f"https://{language}.wikipedia.org/w/api.php"
        )

        self.session = requests.Session()

        self.session.headers.update({
            "User-Agent": (
                "SlideGeniusAI/1.0 "
                "(educational project; "
                "https://github.com/azeumopriscillemiryam/"
                "ai-powerpoint-generator)"
            )
        })

    def query(self, **params):

        response = self.session.get(
            self.api_url,
            params={
                "action": "query",
                "format": "json",
                "formatversion": 2,
                **params
            },
            timeout=30
        )

        response.raise_for_status()

        data = response.json()

        if "error" in data:
            raise RuntimeError(str(data["error"]))

        return data.get("query", {})

    def research(self, topic, max_results=4):

        topic = topic.strip()

        if not topic:
            raise ValueError("Enter a research topic.")

        print(f"Researching: {topic}")

        search = self.query(
            list="search",
            srsearch=topic,
            srnamespace=0,
            srlimit=max_results
        )

        sources = []

        for item in search.get("search", []):

            page = self.query(
                pageids=item["pageid"],
                prop="extracts|info|pageprops",
                explaintext=1,
                exsectionformat="wiki",
                inprop="url",
                ppprop="disambiguation"
            )

            for article in page.get("pages", []):

                if "disambiguation" in article.get(
                    "pageprops", {}
                ):
                    continue

                text = article.get("extract", "").strip()

                if len(text) < 150:
                    continue

                url = article.get("fullurl", "")

                if article.get("lastrevid") and url:
                    url += (
                        f"?oldid={article['lastrevid']}"
                    )

                sources.append({
                    "title": article["title"],
                    "text": text[:20000],
                    "url": url,
                    "origin": "Wikipedia"
                })

        if not sources:
            raise ValueError(
                "No suitable sources found. "
                "Try a different topic."
            )

        print(f"{len(sources)} sources collected.")

        return sources


if __name__ == "__main__":

    agent = ResearchAgent()

    sources = agent.research("Machine Learning")

    for source in sources:

        print("\nTITLE:", source["title"])
        print("URL:", source["url"])
        print("TEXT:", source["text"][:300])
