
from io import BytesIO

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_AUTO_SIZE

from themes.themes import THEMES


class PowerPointGenerator:

    def __init__(self, theme="Corporate"):

        self.theme = THEMES[theme]
        self.prs = Presentation()

        # Widescreen format 16:9
        self.prs.slide_width = Inches(13.333)
        self.prs.slide_height = Inches(7.5)

    def rgb(self, name):
        return RGBColor.from_string(
            self.theme[name]
        )

    def text_box(
        self, slide, text,
        x, y, width, height,
        size=24, bold=False,
        color="text", url=None
    ):

        box = slide.shapes.add_textbox(
            Inches(x), Inches(y),
            Inches(width), Inches(height)
        )

        frame = box.text_frame
        frame.word_wrap = True
        frame.auto_size = MSO_AUTO_SIZE.NONE

        frame.margin_left = Inches(0)
        frame.margin_right = Inches(0)
        frame.margin_top = Inches(0)
        frame.margin_bottom = Inches(0)

        paragraph = frame.paragraphs[0]

        run = paragraph.add_run()
        run.text = text

        if url:
            run.hyperlink.address = url

        font = run.font
        font.name = "Aptos"
        font.size = Pt(size)
        font.bold = bold
        font.color.rgb = self.rgb(color)

        return box

    def new_slide(self):

        slide = self.prs.slides.add_slide(
            self.prs.slide_layouts[6]
        )

        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = self.rgb("background")

        return slide

    def accent_line(self, slide, x, y, width):

        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE,
            Inches(x), Inches(y),
            Inches(width), Inches(0.06)
        )

        shape.fill.solid()
        shape.fill.fore_color.rgb = self.rgb("accent")
        shape.line.fill.background()

    def footer(self, slide, label):

        self.text_box(
            slide, label,
            0.7, 7.0, 11.9, 0.3,
            size=12, color="accent"
        )

    def heading(self, slide, title):

        self.text_box(
            slide, title,
            0.7, 0.5, 11.9, 1.2,
            size=30, bold=True
        )

        self.accent_line(slide, 0.7, 1.85, 1.5)

    def title_slide(self, topic, language):

        slide = self.new_slide()

        self.accent_line(slide, 0.9, 1.8, 2)

        self.text_box(
            slide, topic,
            0.9, 2.0, 11.5, 2.5,
            size=44, bold=True
        )

        subtitle = (
            "Research and key insights"
            if language == "en"
            else "Recherche et points essentiels"
        )

        self.text_box(
            slide, subtitle,
            0.9, 4.9, 11, 0.7,
            size=24, color="accent"
        )

        self.footer(
            slide, "SlideGenius AI"
        )

    def content_slide(self, section):

        slide = self.new_slide()

        self.heading(slide, section["title"])

        for index, bullet in enumerate(
            section["bullets"][:3]
        ):

            self.text_box(
                slide,
                "• " + bullet,
                0.85, 2.15 + index * 1.48,
                11.5, 1.4,
                size=23
            )

        self.footer(
            slide,
            f"Source [{section['source_id']}]"
        )

    def conclusion_slide(self, conclusion, language):

        slide = self.new_slide()

        heading = (
            "Key Takeaways"
            if language == "en"
            else "Points essentiels"
        )

        self.heading(slide, heading)

        for index, item in enumerate(conclusion[:3]):

            text = (
                f"• {item['text']} "
                f"[{item['source_id']}]"
            )

            self.text_box(
                slide, text,
                0.85, 2.15 + index * 1.48,
                11.5, 1.4,
                size=23
            )

        self.footer(slide, "SlideGenius AI")

    def references_slide(self, sources, language):

        slide = self.new_slide()

        self.heading(
            slide,
            "References" if language == "en"
            else "Références documentaires"
        )

        for index, source in enumerate(sources):

            label = (
                f"[{index + 1}] {source['title']}"
                f" — {source['origin']}"
            )

            self.text_box(
                slide, label,
                0.85, 2.15 + index * 0.8,
                11.5, 0.72,
                size=21,
                color="accent",
                url=source.get("url")
            )

        note = (
            "Wikipedia text: CC BY-SA; "
            "verify sources before professional use."
            if language == "en"
            else "Textes Wikipédia : CC BY-SA ; "
                 "vérifier les sources avant utilisation."
        )

        self.text_box(
            slide, note,
            0.85, 5.8, 11.5, 0.85,
            size=15
        )

    def generate(self, plan):

        self.title_slide(
            plan["topic"],
            plan["language"]
        )

        for section in plan["sections"]:
            self.content_slide(section)

        self.conclusion_slide(
            plan["conclusion"],
            plan["language"]
        )

        self.references_slide(
            plan["sources"],
            plan["language"]
        )

        output = BytesIO()
        self.prs.save(output)

        return output.getvalue()
