import markdown
from markdown.extensions.codehilite import CodeHiliteExtension
from markdown.extensions.fenced_code import FencedBlockPreprocessor


def render_markdown(text):
    extensions = [
        "fenced_code",
        "codehilite",
        "tables",
        "toc",
        "nl2br",
        "smarty",
    ]
    extension_configs = {
        "codehilite": {
            "css_class": "highlight",
            "guess_lang": True,
            "noclasses": False,
        },
    }
    md = markdown.Markdown(extensions=extensions, extension_configs=extension_configs)
    return md.convert(text)
