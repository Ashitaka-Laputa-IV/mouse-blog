from app.services.markdown_engine import render_markdown


class TestMarkdownEngine:
    def test_render_heading(self):
        result = render_markdown("# Hello")
        assert "Hello" in result
        assert result.startswith("<h1")

    def test_render_paragraph(self):
        result = render_markdown("This is a paragraph.")
        assert "<p>" in result
        assert "This is a paragraph." in result

    def test_render_bold(self):
        result = render_markdown("**bold text**")
        assert "<strong>" in result
        assert "bold text" in result

    def test_render_italic(self):
        result = render_markdown("*italic text*")
        assert "<em>" in result
        assert "italic text" in result

    def test_render_link(self):
        result = render_markdown("[link](https://example.com)")
        assert 'href="https://example.com"' in result
        assert "link" in result

    def test_render_code_block(self):
        result = render_markdown("```python\nprint('hello')\n```")
        assert "highlight" in result
        assert "print" in result

    def test_render_inline_code(self):
        result = render_markdown("`inline code`")
        assert "<code>" in result
        assert "inline code" in result

    def test_render_unordered_list(self):
        result = render_markdown("- item 1\n- item 2")
        assert "<ul>" in result
        assert "<li>" in result

    def test_render_ordered_list(self):
        result = render_markdown("1. item 1\n2. item 2")
        assert "<ol>" in result
        assert "<li>" in result

    def test_render_blockquote(self):
        result = render_markdown("> quote text")
        assert "<blockquote>" in result
        assert "quote text" in result

    def test_render_table(self):
        md = "| H1 | H2 |\n|---|---|\n| A | B |"
        result = render_markdown(md)
        assert "<table>" in result
        assert "<th>" in result

    def test_render_empty_string(self):
        result = render_markdown("")
        assert result == ""

    def test_render_horizontal_rule(self):
        result = render_markdown("---")
        assert "<hr" in result
