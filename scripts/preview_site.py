#!/usr/bin/env python3
"""
Local preview and template lint for the Jekyll site (no Ruby required).

This script imitates the GitHub Pages build of this repository with the tools
that are available in the ``jekyll`` conda environment: python-liquid renders
the Liquid templates, libsass compiles the stylesheet and pandoc (if found on
PATH) converts Markdown to HTML.

Usage:
    D:/miniconda3/envs/jekyll/python.exe scripts/preview_site.py
    D:/miniconda3/envs/jekyll/python.exe scripts/preview_site.py --serve --port 4100
    D:/miniconda3/envs/jekyll/python.exe scripts/preview_site.py --lint _includes/sidebar.html
    D:/miniconda3/envs/jekyll/python.exe scripts/preview_site.py --sass

With --serve the pages take the stylesheet and the scripts from the local server,
so the newly compiled styles are shown; --url sets another address.

All output is written outside the repository (see --out). Unknown tags and
unknown filters are reported as errors, so the script doubles as a syntax
checker for templates.
"""

import argparse
import datetime
import fnmatch
import io
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.parse
from html import escape as html_escape
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

try:
    import sass
    import yaml
    import liquid
    from liquid import Environment
    from liquid.builtin.expressions import parse_primitive
    from liquid.builtin.expressions._tokenize import tokenize
    from liquid.exceptions import LiquidError, LiquidSyntaxError
    from liquid.filter import with_context
    from liquid.stream import TokenStream
    from liquid.tag import Tag
    from liquid.token import (TOKEN_ASSIGN, TOKEN_COMMA, TOKEN_EOF, TOKEN_EXPRESSION,
                              TOKEN_TAG, TOKEN_WORD)
    from liquid.undefined import is_undefined
except ImportError as err:  # pragma: no cover
    sys.stderr.write(
        "Missing package: %s. Use D:/miniconda3/envs/jekyll/python.exe "
        "(python-liquid, libsass and PyYAML are installed there).\n" % err
    )
    raise SystemExit(2)

TEMP_ROOT = Path(os.environ.get("TEMP", r"C:/Users/skywalker/AppData/Local/Temp")) / "blog-redesign"
DEFAULT_OUT = TEMP_ROOT / "_site"
WORK_DIR = TEMP_ROOT / "work"
MANIFEST_NAME = ".preview_manifest.json"
MARKDOWN_EXTS = (".md", ".markdown", ".mkdown", ".mkdn", ".mkd", ".text")
HTML_EXTS = (".html", ".htm")
POST_RE = re.compile(r"^(\d{4})-(\d{2})-(\d{2})-(.+)\.(markdown|mkdown|mkdn|mkd|md|text)$", re.I)
TZ = datetime.timezone(datetime.timedelta(hours=8))
SPLIT_MARKER = "<!--preview-site-split-7f3a-->"

# Tags of python-liquid that Jekyll 3.x (Liquid 4) on GitHub Pages does not have.
FOREIGN_TAGS = {
    "liquid": "the {% liquid %} tag (Liquid 5)",
    "render": "the {% render %} tag (Liquid 5)",
    "echo": "the {% echo %} tag (Liquid 5)",
}
# Array filters of python-liquid that Jekyll 3.x does not have.
FOREIGN_FILTERS = ("push", "pop", "shift", "unshift", "concat")


# ---------------------------------------------------------------------------
# Errors and warnings
# ---------------------------------------------------------------------------

class Issue:
    """One error or warning with a location inside the site."""

    def __init__(self, level, message, where=None, line=None):
        self.level = level
        self.message = message
        self.where = where
        self.line = line

    def __str__(self):
        text = "%s: %s" % (self.level.upper(), self.message)
        if self.where:
            text += "  [%s%s]" % (
                str(self.where).replace("\\", "/"), ":%d" % self.line if self.line else "")
        return text


def line_of(token):
    """Line number (1-based) of a python-liquid token."""
    try:
        return token.source.count("\n", 0, token.start_index) + 1
    except Exception:  # noqa: BLE001
        return None


def error_position(err, fallback):
    """Return (file, line) of a Liquid error."""
    where = getattr(err, "template_name", None) or fallback
    line = None
    try:
        ctx = err.context()
        if ctx:
            line = ctx[0]
    except Exception:  # noqa: BLE001
        pass
    return str(where), line


def describe_error(err):
    """Human readable one-line message of a Liquid error."""
    msg = getattr(err, "message", None)
    text = str(msg).splitlines()[0] if msg else type(err).__name__
    m = re.search(r"unexpected tag '(\w+)'", text)
    if m and m.group(1) in FOREIGN_TAGS:
        return "%s -- not supported by GitHub Pages (Jekyll 3.x / Liquid 4)" % text
    m = re.search(r"unknown filter '(\w+)'", text)
    if m and m.group(1) in FOREIGN_FILTERS:
        return "%s -- not supported by Jekyll 3.x (use --allow-array-filters to test with them)" % text
    return "%s: %s" % (type(err).__name__, text)


# ---------------------------------------------------------------------------
# Front matter and dates
# ---------------------------------------------------------------------------

FM_RE = re.compile(r"\A(---\s*\n)(.*?)\n?(---|\.\.\.)[ \t]*\s*\n?", re.S)


def split_front_matter(text):
    """Split a file into (front matter dict or None, body)."""
    text = text.lstrip("\ufeff")
    m = FM_RE.match(text)
    if not m:
        return None, text
    try:
        data = yaml.safe_load(m.group(2))
    except yaml.YAMLError as err:
        raise ValueError("invalid YAML front matter: %s" % err) from err
    return (data or {}), text[m.end():]


def read_text(path):
    with open(path, "r", encoding="utf-8", errors="replace", newline=None) as handle:
        return handle.read()


def to_datetime(value):
    """Convert a YAML date / string to an aware datetime in the site time zone."""
    if isinstance(value, datetime.datetime):
        pass
    elif isinstance(value, datetime.date):
        value = datetime.datetime(value.year, value.month, value.day)
    elif isinstance(value, str):
        text = value.strip()
        try:
            value = datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))
        except ValueError:
            m = re.match(r"(\d{4})-(\d{1,2})-(\d{1,2})(?:[ T](\d{1,2}):(\d{2})(?::(\d{2}))?)?", text)
            if not m:
                return None
            value = datetime.datetime(*[int(p or 0) for p in m.groups()])
    else:
        return None
    if value.tzinfo is None:
        value = value.replace(tzinfo=TZ)
    return value


def normalize(obj):
    """Convert plain YAML dates in front matter data to datetime objects."""
    if isinstance(obj, datetime.date):
        return to_datetime(obj)
    if isinstance(obj, dict):
        return {key: normalize(val) for key, val in obj.items()}
    if isinstance(obj, list):
        return [normalize(val) for val in obj]
    return obj


def slugify(text, mode=None):
    """Jekyll's slugify: keep letters and digits, replace the rest with '-'."""
    text = str(text).strip()
    if mode == "raw":
        return text
    if mode == "ascii":
        kept = "abcdefghijklmnopqrstuvwxyz0123456789"
        return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    chars = "".join(ch if ch.isalnum() else "-" for ch in text)
    return re.sub(r"-+", "-", chars).strip("-").lower()


def escape_path(url):
    """Percent-encode a URL path the way Jekyll does for page.url."""
    return urllib.parse.quote(url, safe="/-._~!$&'()*+,;=:@")


# ---------------------------------------------------------------------------
# Liquid: Jekyll style include tag and jekyll-feed meta tag
# ---------------------------------------------------------------------------

QUOTED_FILTER_RE = re.compile(r"\|\s*(\"[^\"\n]*\"|'[^'\n]*')")
PAREN_FILTER_RE = re.compile(r"\(\s*([\w.\-]+(?:\[[^\]\n]*\])*\s*\|[^()\n]*?)\s*\)")
MODULO_RE = re.compile(r"([\w.\[\]]+)\s*%\s*([\w.\[\]]+)")
TAG_RE = re.compile(r"\{%-?[^\n{}]*?-?%\}")
FOR_FILTER_RE = re.compile(r"^(\{%-?\s*for\s+\w+\s+in\s+)([^|%-][^|%]*?)\s*(\|[^%]*?)(\s*-?%\})$")


def compat_rewrite(source):
    """Rewrite constructs that Ruby Liquid accepts and python-liquid rejects.

    1. A parenthesised filtered expression: ``(a | split: ',' | sort:0)``.
    2. A quoted string in filter position: ``{{ x | "some text" }}``. Ruby
       treats the string as the name of a filter; it only fails if executed.
    3. The modulo operator in a condition: ``{% if a % 2 == 0 %}``. The result
       is assigned to a helper variable before the tag.
    4. Filters on the collection of a ``for`` tag: ``{% for x in a | sort %}``.
       The collection is assigned to a helper variable before the tag.

    Returns the rewritten source and the line numbers that were changed. Only
    line numbers are preserved, the columns shift.
    """
    lines = set()
    counter = [0]

    def note(index):
        lines.add(source.count("\n", 0, index) + 1)

    def paren(m):
        note(m.start())
        return m.group(1)

    def quoted(m):
        note(m.start())
        return "| __jekyll_quoted_filter: " + m.group(1)

    def tag(m):
        text = m.group(0)
        head = re.match(r"\{%-?\s*(\w+)", text)
        if not head or head.group(1) not in ("if", "elsif", "unless", "for"):
            return text
        if head.group(1) == "for":
            fm = FOR_FILTER_RE.match(text)
            if fm:
                note(m.start())
                counter[0] += 1
                helper = "__pv_for_%d" % counter[0]
                return "{%% assign %s = %s %s %%}%s%s%s" % (
                    helper, fm.group(2), fm.group(3), fm.group(1), helper, fm.group(4))
            return text
        if MODULO_RE.search(text):
            note(m.start())
            counter[0] += 1

            def modulo(mm):
                counter[0] += 1
                helper = "__pv_mod_%d" % counter[0]
                assigns.append("{%% assign %s = %s | modulo: %s %%}" % (helper, mm.group(1), mm.group(2)))
                return helper

            assigns = []
            rewritten = MODULO_RE.sub(modulo, text)
            return "".join(assigns) + rewritten
        return text

    fixed = PAREN_FILTER_RE.sub(paren, source)
    fixed = QUOTED_FILTER_RE.sub(quoted, fixed)
    fixed = TAG_RE.sub(tag, fixed)
    return fixed, sorted(lines)


class JekyllInclude(Tag):
    """``{% include %}`` with Jekyll syntax.

    * The name may be unquoted and without ``.html`` (``base_path``, ``head/custom``).
    * ``key=value`` arguments are bound to ``include.key``.
    * The partial shares the scope of the parent template: an ``assign`` inside
      the partial is visible outside.
    """

    name = "include"
    block = False

    def parse(self, stream):
        # The lexer yields the tag word and its arguments as one unscanned string;
        # the name (which may contain '/') is taken from it by regular expression,
        # only the ``key=value`` arguments are tokenised.
        token = stream.eat(TOKEN_TAG)
        if stream.current.kind != TOKEN_EXPRESSION:
            raise LiquidSyntaxError("expected the name of a partial after 'include'", token=token)
        expr_token = stream.current
        # Note: the parser advances past the expression token itself.
        rest = expr_token.value.strip()
        m = re.match(r"([\"'])(.*?)\1(.*)$", rest, re.S)
        if m:
            name = ("quote", m.group(2))
            args_text = m.group(3)
        else:
            m = re.match(r"(\{\{.*?\}\}|[^\s,]+)(.*)$", rest, re.S)
            if not m:
                raise LiquidSyntaxError("expected the name of a partial after 'include'", token=token)
            name = ("bare", m.group(1))
            args_text = m.group(2)
        args = self._parse_args(args_text, expr_token) if args_text.strip() else []
        node = JekyllIncludeNode(token, name, args)
        node.env = self.env
        return node

    def _parse_args(self, args_text, token):
        """Parse ``key=value`` pairs of an include tag."""
        args = []
        stream2 = TokenStream(tokenize(args_text, parent_token=token))
        while stream2.current.kind != TOKEN_EOF:
            if stream2.current.kind == TOKEN_COMMA:
                next(stream2)
                continue
            tok = stream2.current
            if tok.kind != TOKEN_WORD:
                raise LiquidSyntaxError(
                    "expected 'key=value' in include, found '%s'" % tok.value, token=tok)
            key = next(stream2).value
            if stream2.current.kind != TOKEN_ASSIGN:
                raise LiquidSyntaxError("expected '=' after '%s' in include" % key, token=tok)
            next(stream2)
            args.append((key, parse_primitive(self.env, stream2)))
        return args


class JekyllIncludeNode(liquid.ast.Node):
    __slots__ = ("name", "args", "env")

    def __init__(self, token, name, args):
        super().__init__(token)
        self.name = name
        self.args = args
        self.blank = False

    def include_name(self, context):
        kind, text = self.name
        if kind == "quote" or text.startswith("{{"):
            # A quoted or interpolated name may contain Liquid and is rendered first.
            return self.env.jekyll.parse_liquid(text, "<include>").render_with(context).strip()
        return text

    def render_to_output(self, context, buffer):
        name = str(self.include_name(context))
        template = self.env.jekyll.get_include(name, context, self.token)
        args = {key: value.evaluate(context) for key, value in self.args}
        with context.extend({"include": args}, template=template):
            try:
                template.render_with_context(context, buffer, partial=True)
            except LiquidError as err:
                if not getattr(err, "template_name", None):
                    err.template_name = template.full_name()
                raise
        return True


class FeedMeta(Tag):
    """``{% feed_meta %}`` of jekyll-feed: a <link> to the Atom feed."""

    name = "feed_meta"
    block = False

    def parse(self, stream):
        return FeedMetaNode(stream.eat(TOKEN_TAG))


class FeedMetaNode(liquid.ast.Node):
    def render_to_output(self, context, buffer):
        site = self.env.jekyll.site
        url = str(site.get("url", "")).rstrip("/") + "/"
        path = (site.get("atom_feed") or {}).get("path")
        url += str(path).lstrip("/") if path else "feed.xml"
        buffer.write('<link type="application/atom+xml" rel="alternate" href="%s" title="%s" />' % (
            url, html_escape(str(site.get("title", "")))))
        return True


# ---------------------------------------------------------------------------
# Markdown (pandoc) and a small markdownify
# ---------------------------------------------------------------------------

def find_pandoc():
    return shutil.which("pandoc")


KRAMDOWN_ATTR_LINE_RE = re.compile(r"^[ \t]*\{::?[^\n]*\}[ \t]*$", re.M)
# The lists only ({: .notice}); the {::nomarkdown} / {:/nomarkdown} markers leave no styles to miss.
KRAMDOWN_IAL_RE = re.compile(r"^[ \t]*\{:(?!:|/)[^\n]*\}[ \t]*$", re.M)


def clean_kramdown(text):
    """Drop kramdown attribute lists (``{: .notice}``) and the ``{::nomarkdown}`` markers that pandoc would print."""
    return KRAMDOWN_ATTR_LINE_RE.sub("", text)


# Elements that kramdown reads, from the tag at the left margin up to its
# closing tag, as one HTML block in which blank lines have no effect. Void
# elements and <p>, which may be left open, are left out: a block is only
# followed when its end is certain.
HTML_BLOCK_START_RE = re.compile(
    r"^<(div|h[1-6]|ul|ol|li|dl|dt|dd|table|blockquote|figure|figcaption|section|article|aside|"
    r"details|summary|nav|header|footer|main|center|iframe)\b", re.I)
VERBATIM_START_RE = re.compile(r"^\s*<(pre|script|style|textarea)\b", re.I)
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")


def join_html_blocks(text):
    """Drop the blank lines inside HTML blocks, as kramdown sees them.

    The markup that Liquid inserts (the list items of the archive pages, for
    example) is indented and has blank lines between its tags. kramdown passes
    it through as one block; the CommonMark rules of pandoc's GFM reader end
    the block at the first blank line and turn the indented lines after it into
    a code block. Fenced code samples and <pre>, <script>, <style> and
    <textarea> elements are copied unchanged.
    """
    out = []
    block = None     # element of the HTML block being passed through
    depth = 0        # its open tags not yet closed
    verbatim = None  # element whose blank lines are part of its content
    fence = None     # (marker, length) of the fenced code sample being copied
    for line in text.split("\n"):
        marker = FENCE_RE.match(line)
        if fence:
            if marker and marker.group(1)[0] == fence[0] and len(marker.group(1)) >= fence[1] \
                    and not marker.group(2).strip():
                fence = None
            out.append(line)
            continue
        if marker:
            fence = (marker.group(1)[0], len(marker.group(1)))
            out.append(line)
            continue
        if block is None:
            start = HTML_BLOCK_START_RE.match(line)
            if not start:
                out.append(line)
                continue
            block = start.group(1).lower()
            depth = 0
        if verbatim is not None:
            out.append(line)
            if re.search(r"</%s\s*>" % verbatim, line, re.I):
                verbatim = None
            continue
        if not line.strip():
            continue
        inner = VERBATIM_START_RE.match(line)
        if inner and not re.search(r"</%s\s*>" % inner.group(1), line, re.I):
            verbatim = inner.group(1).lower()
        depth += len(re.findall(r"<%s\b" % block, line, re.I))
        depth -= len(re.findall(r"</%s\s*>" % block, line, re.I))
        out.append(line)
        if depth <= 0:
            block = None
    return "\n".join(out)


def markdown_batch(sources, issues):
    """Convert a list of Markdown strings to HTML with one pandoc call."""
    if not sources:
        return []
    pandoc = find_pandoc()
    if pandoc is None:
        issues.append(Issue("warning", "pandoc not found on PATH: article bodies are shown as plain text"))
        return ["<pre>%s</pre>" % html_escape(s) for s in sources]
    sep = "\n\n" + SPLIT_MARKER + "\n\n"
    # Syntax colours of code come from rouge on GitHub Pages; pandoc's own
    # highlighting uses other class names that the theme does not style.
    cmd = [pandoc, "-f", "gfm", "-t", "html", "--wrap=none", "--no-highlight",
           "--math-method=mathjax"]
    try:
        proc = subprocess.run(cmd, input=sep.join(sources).encode("utf-8"), stdout=subprocess.PIPE,
                              stderr=subprocess.PIPE, timeout=300)
        if proc.returncode != 0:
            raise RuntimeError(proc.stderr.decode("utf-8", "replace").strip())
        # pandoc writes Windows line endings on Windows.
        html = proc.stdout.decode("utf-8", "replace").replace("\r\n", "\n").replace("\r", "\n")
        parts = html.split(SPLIT_MARKER)
        if len(parts) != len(sources):
            raise RuntimeError("pandoc output could not be split into %d parts" % len(sources))
    except Exception as err:  # noqa: BLE001
        issues.append(Issue("warning", "pandoc failed (%s): article bodies are shown as plain text" % err))
        return ["<pre>%s</pre>" % html_escape(s) for s in sources]
    return [blank_lines_between_blocks(restore_math_delimiters(part.strip("\n"))) for part in parts]


INLINE_MATH_RE = re.compile(r"<span class=\"math inline\">\\\((.*?)\\\)</span>", re.S)
DISPLAY_MATH_RE = re.compile(r"<span class=\"math display\">\\\[(.*?)\\\]</span>", re.S)
BLOCK_START_RE = re.compile(
    r"^<(p|div|h[1-6]|ul|ol|li|dl|table|blockquote|pre|figure|figcaption|section|article|aside|hr|details|summary|style|script)\b",
    re.I)


def restore_math_delimiters(html_text):
    """Let formulas use the ``$`` and ``$$`` delimiters that the site's MathJax expects."""
    html_text = DISPLAY_MATH_RE.sub(lambda m: "$$" + m.group(1) + "$$", html_text)
    return INLINE_MATH_RE.sub(lambda m: "$" + m.group(1) + "$", html_text)


CONTAINER_RE = re.compile(
    r"<(/?)(blockquote|ul|ol|li|dl|dt|dd|table|thead|tbody|tfoot|tr|div|figure|figcaption|section|article|aside|details|summary|pre)\b",
    re.I)


def blank_lines_between_blocks(html_text):
    """Separate top-level blocks with a blank line, as kramdown does.

    Jekyll takes the excerpt from the text before the first blank line, so
    this is needed for the excerpt to be the first paragraph. Blocks nested in
    another block (a list item, a table row) are left alone.
    """
    out = []
    in_pre = False
    depth = 0
    for line in html_text.split("\n"):
        stripped = line.lstrip()
        if in_pre:
            out.append(line)
            if "</pre>" in line:
                in_pre = False
            continue
        if stripped.startswith("<pre"):
            in_pre = True
            out.append(line)
            continue
        if out and depth == 0 and stripped.startswith("<") and BLOCK_START_RE.match(stripped):
            out.append("")
        out.append(line)
        for closing in CONTAINER_RE.findall(line):
            depth += -1 if closing[0] else 1
        depth = max(0, depth)
    return "\n".join(out)


BLOCK_TAG_RE = re.compile(
    r"^\s*<(p|div|h[1-6]|ul|ol|li|table|blockquote|pre|figure|section|article|hr|img|iframe|video|audio|details|summary|style|script)\b",
    re.I)


def inline_text(s):
    s = re.sub(r"!\[([^\]]*)\]\(([^)\s]+)[^)]*\)", r'<img src="\2" alt="\1">', s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)[^)]*\)", r'<a href="\2">\1</a>', s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<em>\1</em>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    return s


def inline_markdown(s):
    """Convert Markdown in the text between HTML tags; tags stay as they are."""
    parts = re.split(r"(<[^>]+>)", s)
    return "".join(p if i % 2 else inline_text(p) for i, p in enumerate(parts))


def markdownify(text):
    """Convert Markdown in a (often already HTML) string, as Jekyll's filter does."""
    if is_undefined(text) or text is None:
        return ""
    if not isinstance(text, str):
        text = str(text)
    text = str(text).replace("\r\n", "\n")
    if not text.strip():
        return ""
    out = []
    for para in re.split(r"\n\s*\n", text):
        if not para.strip():
            continue
        if BLOCK_TAG_RE.match(para):
            out.append(inline_markdown(para.strip("\n")))
        else:
            out.append("<p>" + inline_markdown(para.strip("\n")) + "</p>")
    return "\n\n".join(out)


def number_of_words(text):
    if text is None or is_undefined(text):
        return 0
    return len(str(text).split())


def _mutate(arr, how):
    """pop/shift return the removed element, like Ruby's Array methods."""
    return arr.pop() if how == "pop" else arr.pop(0)


def jsonify(value):
    if value is None or (is_undefined(value) and value.__liquid__() is None):
        return "null"
    return json.dumps(value, ensure_ascii=False, separators=(",", ":"), default=str)


# ---------------------------------------------------------------------------
# The renderer
# ---------------------------------------------------------------------------

class Renderer:
    """The Liquid environment plus all Jekyll-specific filters."""

    def __init__(self, site_obj, root, issues, allow_array_filters=False):
        self.site = site_obj
        self.root = root
        self.issues = issues
        self.allow_array_filters = allow_array_filters
        self.includes = {}
        self.predicate_cache = {}
        self.env = Environment(strict_filters=True, autoescape=False)
        self.env.keyword_assignment = True
        self.env.jekyll = self
        for tag_name in FOREIGN_TAGS:
            self.env.tags.pop(tag_name, None)
        self.builtin_date = self.env.filters["date"]
        self.env.tags.pop("include", None)
        self.env.add_tag(JekyllInclude)
        self.env.add_tag(FeedMeta)
        self._register_filters()
        self.env.globals = {"site": site_obj, "jekyll": {"environment": "production", "version": "3.9"}}

    def _register_filters(self):
        add = self.env.add_filter
        add("date", self._f_date)
        add("__jekyll_quoted_filter", self._f_quoted)
        add("jsonify", jsonify)
        add("markdownify", markdownify)
        add("number_of_words", number_of_words)
        add("slugify", slugify)
        add("xml_escape", lambda text: html_escape("" if is_undefined(text) else str(text), quote=True))
        add("cgi_escape", lambda text: urllib.parse.quote_plus("" if is_undefined(text) else str(text)))
        add("uri_escape", lambda text: urllib.parse.quote("" if is_undefined(text) else str(text),
                                                         safe="!#$&'()*+,/:;=?@[]~"))
        add("relative_url", self._f_relative_url)
        add("absolute_url", self._f_absolute_url)
        add("strip_slash", lambda text: "" if is_undefined(text) else str(text).rstrip("/"))
        add("array_to_sentence_string", self._f_sentence)
        add("to_integer", self._f_to_integer)
        add("number_with_delimiter", self._f_delimiter)
        add("sample", lambda arr: list(arr)[0] if arr else None)
        add("where_exp", self._f_where_exp)
        add("group_by", self._f_group_by)
        add("group_by_exp", self._f_group_by_exp)
        add("date_to_xmlschema", self._f_to_xmlschema)
        add("date_to_string", lambda v: self._f_date(v, "%d %b %Y"))
        add("date_to_long_string", lambda v: self._f_date(v, "%d %B %Y"))
        add("date_to_rfc822", lambda v: self._f_date(v, "%a, %d %b %Y %H:%M:%S %z"))
        if self.allow_array_filters:
            add("push", lambda arr, item: list(arr) + [item])
            add("pop", lambda arr: _mutate(list(arr), "pop"))
            add("shift", lambda arr: _mutate(list(arr), "shift"))
            add("unshift", lambda arr, item: [item] + list(arr))
            add("concat", lambda a, b: list(a) + list(b))

    # -- filters -----------------------------------------------------------
    def _f_date(self, value, fmt=None):
        if value is None or is_undefined(value):
            return ""
        if isinstance(value, str):
            if value in ("now", "today"):
                value = datetime.datetime.now(TZ)
            else:
                value = to_datetime(value)
                if value is None:
                    return str(value)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return str(value)
        if not fmt or is_undefined(fmt):
            return str(value)
        try:
            return value.strftime(str(fmt))
        except (ValueError, AttributeError):
            return self.builtin_date(value, fmt)

    def _f_quoted(self, value, name=None):
        raise LiquidError("unknown filter '%s' (a quoted string is used as a filter name)" % name)

    def _as_list(self, value):
        if is_undefined(value) or value is None:
            return []
        if isinstance(value, dict):
            return list(value.items())
        return list(value)

    def _relative_url(self, path):
        base = str(self.site.get("baseurl") or "")
        path = "" if is_undefined(path) or path is None else str(path)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", path):
            return path
        if not path:
            return base or "/"
        url = base + (path if path.startswith("/") else "/" + path)
        return re.sub(r"(?<!:)//", "/", url)

    def _f_relative_url(self, path):
        return self._relative_url(path)

    def _f_absolute_url(self, path):
        rel = self._f_relative_url(path)
        if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", rel):
            return rel
        return str(self.site.get("url") or "").rstrip("/") + rel

    def _f_sentence(self, value):
        items = [str(v) for v in self._as_list(value)]
        if not items:
            return ""
        if len(items) == 1:
            return items[0]
        return ", ".join(items[:-1]) + ", and " + items[-1]

    def _f_to_integer(self, value):
        try:
            return int(float(str(value)))
        except (TypeError, ValueError):
            return 0

    def _f_delimiter(self, value, delimiter=",", separator="."):
        try:
            num = float(str(value).replace(",", ""))
        except ValueError:
            return value
        whole, _, frac = ("%f" % num).partition(".")
        whole = re.sub(r"\B(?=(\d{3})+(?!\d))", str(delimiter), whole.lstrip("-"))
        frac = frac.rstrip("0")
        text = ("" if num < 0 else "") + (("-" if num < 0 else "") + whole)
        return text + (str(separator) + frac if frac else "")

    def _evaluate(self, expr, var, item, tag_if, context):
        """Evaluate a Liquid condition (tag_if) or expression for one item.

        The expression is evaluated inside the calling template's context, so
        variables such as ``site`` or loop variables are visible as in Jekyll.
        """
        key = (expr, var, tag_if)
        if key not in self.predicate_cache:
            source = "{% if " + expr + " %}1{% endif %}" if tag_if else "{{ " + expr + " }}"
            self.predicate_cache[key] = self.env.parse(source)
        buffer = io.StringIO()
        with context.extend({str(var): item}):
            self.predicate_cache[key].render_with_context(context, buffer, partial=True)
        return buffer.getvalue()

    @with_context
    def _f_where_exp(self, items, var, expr, *, context):
        items = self._as_list(items)
        return [item for item in items
                if self._evaluate(str(expr), var, item, True, context).strip() == "1"]

    def _f_group_by(self, items, prop):
        groups, order = {}, []
        for item in self._as_list(items):
            name = item.get(prop) if isinstance(item, dict) else None
            if name not in groups:
                groups[name] = {"name": name, "items": [], "size": 0}
                order.append(name)
            groups[name]["items"].append(item)
            groups[name]["size"] += 1
        return [groups[name] for name in order]

    @with_context
    def _f_group_by_exp(self, items, var, expr, *, context):
        groups, order = {}, []
        for item in self._as_list(items):
            name = self._evaluate(str(expr), var, item, False, context)
            if name not in groups:
                groups[name] = {"name": name, "items": [], "size": 0}
                order.append(name)
            groups[name]["items"].append(item)
            groups[name]["size"] += 1
        return [groups[name] for name in order]

    def _f_to_xmlschema(self, value):
        dt = to_datetime(value) if not isinstance(value, datetime.datetime) else value
        return dt.isoformat() if dt else ""

    # -- parsing and partials ----------------------------------------------
    # GitHub Pages (Jekyll 3.10) reads the expression of where_exp as a single comparison;
    # and and or are understood by Liquid itself, but not by that filter there.
    WHERE_EXP_RE = re.compile(
        r"\bwhere_exp\s*:\s*(?:\"[^\"]*\"|'[^']*')\s*,\s*(\"[^\"]*\"|'[^']*')")
    LOGIC_WORD_RE = re.compile(r"(?:^|\s)(and|or)(?:\s|$)")

    def check_where_exp(self, source, relpath):
        found = 0
        for match in self.WHERE_EXP_RE.finditer(source):
            expression = match.group(1)[1:-1].replace("\\\"", "\"")
            without_strings = re.sub(r"\"[^\"\n]*\"|'[^'\n]*'", " ", expression)
            word = self.LOGIC_WORD_RE.search(without_strings)
            if word:
                self.issues.append(Issue(
                    "error", "where_exp with '%s': GitHub Pages (Jekyll 3.10) accepts a single "
                    "comparison only; filter twice or use a loop" % word.group(1),
                    relpath, source.count("\n", 0, match.start()) + 1))
                found += 1
        return found

    def parse_liquid(self, source, relpath):
        """Parse a template; retry with Jekyll-compatible rewrites if needed."""
        self.check_where_exp(source, relpath)
        try:
            return self.env.parse(source, name=relpath)
        except LiquidSyntaxError as first:
            fixed, lines = compat_rewrite(source)
            if fixed == source:
                raise
            try:
                template = self.env.parse(fixed, name=relpath)
            except LiquidSyntaxError:
                # The rewrite did not help: report the original problem.
                raise first from None
            for line in lines:
                self.issues.append(Issue(
                    "warning", "Liquid syntax that python-liquid rejects was rewritten before parsing "
                    "(see compat_rewrite)", relpath, line))
            return self.env.parse(fixed, name=relpath)

    def find_include_file(self, name):
        rel = str(name).lstrip("/")
        if ".." in Path(rel).parts:
            return None
        for cand in (rel, rel + ".html"):
            path = self.root / "_includes" / cand
            if path.is_file():
                return cand, path
        return None

    def get_include(self, name, context, token):
        found = self.find_include_file(name)
        if not found:
            err = LiquidError("could not locate the included file '%s' in _includes/" % name, token=token)
            err.template_name = context.template.full_name() if context.template else None
            raise err
        rel, path = found
        relname = "_includes/" + rel
        if relname not in self.includes:
            self.includes[relname] = self.parse_liquid(read_text(path), relname)
        return self.includes[relname]

    def walk(self, nodes):
        """Yield every node of a parse tree (without loading partials)."""
        for node in nodes:
            yield node
            children = getattr(node, "children", None)
            if callable(children):
                try:
                    kids = list(children(None, include_partials=False))
                except Exception:  # noqa: BLE001
                    kids = []
                for kid in self.walk(kids):
                    yield kid

    def audit(self, template, relpath):
        """Report filters that do not exist, even inside branches never executed."""
        count = 0
        for node in self.walk(template.nodes):
            expressions = getattr(node, "expressions", None)
            if not callable(expressions):
                continue
            for expr in expressions():
                for flt in getattr(expr, "filters", None) or []:
                    if flt.name not in self.env.filters:
                        self.issues.append(Issue(
                            "error", "unknown filter '%s'%s" % (
                                flt.name, " (not supported by Jekyll 3.x; see --allow-array-filters)"
                                if flt.name in FOREIGN_FILTERS else ""),
                            relpath, line_of(node.token)))
                        count += 1
        return count

    def render(self, template, relpath, **data):
        """Render a template and turn Liquid errors into issues at file and line."""
        try:
            return template.render(**data)
        except LiquidError as err:
            where, line = error_position(err, relpath)
            self.issues.append(Issue("error", describe_error(err), where, line))
            return None


# ---------------------------------------------------------------------------
# The site
# ---------------------------------------------------------------------------

class Site:
    """Reads the repository and mimics the Jekyll site object."""

    def __init__(self, root, issues, allow_array_filters=False, url=None):
        self.root = root
        self.issues = issues
        self.allow_array_filters = allow_array_filters
        self.url_override = url  # replaces the url of _config.yml when given
        self.config = {}
        self.data = {}
        self.layouts = {}
        self.pages = []
        self.posts = []
        self.collections = {}
        self.docs = []
        self.site = {}
        self.renderer = None

    # -- loading -----------------------------------------------------------
    def load(self):
        self.config = normalize(yaml.safe_load(read_text(self.root / "_config.yml")) or {})
        if self.url_override:
            self.config["url"] = self.url_override
        self.data = self._load_data(self.root / "_data")
        self._load_layouts()
        self._load_docs()
        self._build_site()
        self.renderer = Renderer(self.site, self.root, self.issues, self.allow_array_filters)

    def _load_data(self, folder):
        data = {}
        if not folder.is_dir():
            return data
        for entry in sorted(folder.iterdir()):
            if entry.name.startswith((".", "_")):
                continue
            if entry.is_dir():
                data[entry.name] = self._load_data(entry)
            elif entry.suffix.lower() in (".yml", ".yaml"):
                try:
                    data[entry.stem] = normalize(yaml.safe_load(read_text(entry)))
                except yaml.YAMLError as err:
                    self.issues.append(Issue("error", "invalid YAML: %s" % err, entry))
            elif entry.suffix.lower() == ".json":
                try:
                    with open(entry, "r", encoding="utf-8") as handle:
                        data[entry.stem] = json.load(handle)
                except ValueError as err:
                    self.issues.append(Issue("error", "invalid JSON: %s" % err, entry))
        return data

    def _load_layouts(self):
        folder = self.root / "_layouts"
        if not folder.is_dir():
            return
        for path in sorted(folder.glob("**/*")):
            if not path.is_file() or path.suffix.lower() not in HTML_EXTS + MARKDOWN_EXTS:
                continue
            name = path.relative_to(folder).as_posix()[:-len(path.suffix)]
            try:
                data, body = split_front_matter(read_text(path))
            except ValueError as err:
                self.issues.append(Issue("error", str(err), path.relative_to(self.root)))
                continue
            self.layouts[name] = (normalize(data or {}), body)

    def _iter_files(self, folder, exts):
        if not folder.is_dir():
            return
        for path in sorted(folder.rglob("*")):
            if not path.is_file() or path.suffix.lower() not in exts:
                continue
            rel = path.relative_to(folder)
            if any(part.startswith(("_", ".")) for part in rel.parts):
                continue
            yield path

    def _load_docs(self):
        defaults = self.config.get("defaults") or []
        coll_cfg = self.config.get("collections") or {}
        now = datetime.datetime.now(TZ)

        def make(path, label, is_page):
            rel = path.relative_to(self.root).as_posix()
            try:
                data, body = split_front_matter(read_text(path))
            except ValueError as err:
                self.issues.append(Issue("error", str(err), rel))
                return None
            if data is not None and not isinstance(data, dict):
                self.issues.append(Issue("error", "front matter is not a mapping", rel))
                return None
            doc = normalize(data or {})
            for rule in defaults:
                scope = rule.get("scope") or {}
                kind = scope.get("type")
                matched = (
                    kind in (None, "all")
                    or (kind == "posts" and label == "posts")
                    or (kind == "pages" and is_page)
                    or (kind == label and kind not in ("posts", "pages")))
                if matched and (not scope.get("path") or rel.startswith(str(scope["path"]))):
                    for key, val in (rule.get("values") or {}).items():
                        doc.setdefault(key, normalize(val))
            convert = path.suffix.lower() in MARKDOWN_EXTS
            doc.update({
                "path": rel,
                "collection": None if is_page else label,
                "name": path.name,
                "basename": path.stem,
                "ext": ".html" if convert else path.suffix,
                "_body": body,
                "_convert": convert,
                "_date": None,
            })
            stem = path.stem
            m = POST_RE.match(path.name)
            file_date = datetime.datetime(int(m.group(1)), int(m.group(2)), int(m.group(3)), tzinfo=TZ) if m else None
            date = doc.get("date")
            date = to_datetime(date) if date is not None else None
            doc["_date"] = date or file_date
            if label == "posts" and not is_page:
                doc["date"] = doc["_date"] or now
                cats = doc.get("categories") or doc.get("category") or []
                doc["categories"] = [cats] if isinstance(cats, str) else list(cats)
                tags = doc.get("tags") or []
                doc["tags"] = [tags] if isinstance(tags, str) else list(tags)
            else:
                if date is not None:
                    doc["date"] = date
                if m:
                    stem = m.group(4)
            if not doc.get("slug"):
                doc["slug"] = slugify(stem)
            coll_dir = "_" + str(label)
            inside = Path(rel).relative_to(coll_dir).as_posix() if not is_page else rel
            doc["_coll_path"] = inside[:-len(path.suffix)] if inside.endswith(path.suffix) else inside
            return doc

        for entry in self.config.get("include") or []:
            folder = self.root / str(entry)
            for path in self._iter_files(folder, MARKDOWN_EXTS + HTML_EXTS):
                doc = make(path, None, True)
                if doc is not None:
                    self.pages.append(doc)
        self.posts_dir = self.root / "_posts"
        for path in self._iter_files(self.posts_dir, MARKDOWN_EXTS):
            if POST_RE.match(path.name):
                doc = make(path, "posts", False)
                if doc is not None:
                    self.posts.append(doc)
        for label in coll_cfg:
            folder = self.root / ("_" + str(label))
            docs = []
            for path in self._iter_files(folder, MARKDOWN_EXTS + HTML_EXTS):
                doc = make(path, str(label), False)
                if doc is not None:
                    docs.append(doc)
            docs.sort(key=lambda d: (d["_date"] or datetime.datetime.min.replace(tzinfo=TZ), d["path"]))
            self.collections[str(label)] = docs
        self.posts.sort(key=lambda d: (d["_date"] or datetime.datetime.min.replace(tzinfo=TZ), d["path"]), reverse=True)
        self.pages.sort(key=lambda d: d["path"])
        for label, docs in self.collections.items():
            for index, doc in enumerate(docs):
                doc["next"] = docs[index - 1] if index > 0 else None
                doc["previous"] = docs[index + 1] if index + 1 < len(docs) else None
        for index, post in enumerate(self.posts):
            post["next"] = self.posts[index - 1] if index > 0 else None
            post["previous"] = self.posts[index + 1] if index + 1 < len(self.posts) else None
        self.docs = self.pages + self.posts + [d for docs in self.collections.values() for d in docs]
        for doc in self.docs:
            self._set_url(doc)

    def _set_url(self, doc):
        label = doc["collection"]
        is_page = label is None
        date = doc["_date"] or datetime.datetime.now(TZ)
        slug = str(doc.get("slug") or "")
        cats = "/".join(slugify(c) for c in (doc.get("categories") or []))
        if is_page:
            inside = Path(doc["path"]).relative_to(doc["path"].split("/")[0]).as_posix()
        values = {
            ":categories": cats, ":year": "%04d" % date.year, ":month": "%02d" % date.month,
            ":i_month": str(date.month), ":day": "%02d" % date.day, ":i_day": str(date.day),
            ":short_year": "%02d" % (date.year % 100), ":hour": "%02d" % date.hour,
            ":minute": "%02d" % date.minute, ":second": "%02d" % date.second,
            ":title": slug, ":slug": slug, ":collection": label or "", ":path": doc["_coll_path"],
            ":name": doc["basename"], ":output_ext": "html",
        }
        template = doc.get("permalink")
        if template is not None and not isinstance(template, str):
            self.issues.append(Issue("error", "permalink must be a string", doc["path"]))
            template = None
        if template is None and is_page:
            template = "/" + inside[:-len(Path(inside).suffix)] + ".html"
        elif template is None and label == "posts":
            template = str(self.config.get("permalink") or "/:categories/:title/")
        elif template is None:
            cfg = (self.config.get("collections") or {}).get(label) or {}
            template = str(cfg.get("permalink") or "/:collection/:path/")
        url = template
        for key in sorted(values, key=len, reverse=True):
            url = url.replace(key, values[key])
        if not url.startswith("/"):
            url = "/" + url
        doc["url"] = escape_path(url)
        doc["_url_raw"] = url
        # Pages have no id in Jekyll; only posts and collection documents have.
        doc["id"] = url.rstrip("/") if not is_page else None
        out = url
        if out.endswith("/") or not re.search(r"\.[^/]+$", out):
            out = out.rstrip("/") + "/index.html"
        doc["_out"] = out.lstrip("/")

    def _build_site(self):
        site = dict(self.config)
        site["data"] = self.data
        site["posts"] = self.posts
        site["pages"] = self.pages
        site["documents"] = [d for docs in self.collections.values() for d in docs]
        site["static_files"] = []
        site["html_pages"] = list(self.pages)
        site["related_posts"] = []
        site["time"] = datetime.datetime.now(TZ)
        collections = []
        for label, docs in self.collections.items():
            cfg = dict((self.config.get("collections") or {}).get(label) or {})
            cfg.setdefault("output", False)
            collections.append({
                "label": label, "docs": docs, "files": [],
                "output": bool(cfg.get("output")),
                "relative_directory": "_" + label, "directory": str(self.root / ("_" + label)),
            })
            site[label] = docs
        collections.insert(0, {
            "label": "posts", "docs": self.posts, "files": [], "output": True,
            "relative_directory": "_posts", "directory": str(self.posts_dir)})
        site["collections"] = collections
        categories, tags = {}, {}
        for post in self.posts:
            if post.get("published") is False:
                continue
            for cat in post.get("categories") or []:
                categories.setdefault(cat, []).append(post)
            for tag in post.get("tags") or []:
                tags.setdefault(tag, []).append(post)
        site["categories"] = {key: categories[key] for key in sorted(categories, key=str.lower)}
        site["tags"] = {key: tags[key] for key in sorted(tags, key=str.lower)}
        self.site = site

    # -- rendering ---------------------------------------------------------
    def layout_chain(self, doc):
        name = doc.get("layout")
        chain, seen = [], set()
        while name:
            if name not in self.layouts:
                fallback = "default" if name != "default" and "default" in self.layouts else None
                self.issues.append(Issue(
                    "warning", "layout '%s' does not exist, falling back to 'default' "
                    "as GitHub Pages does" % name, doc["path"]))
                if fallback is None:
                    return None
                name = fallback
            if name in seen:
                self.issues.append(Issue("error", "layout cycle at '%s'" % name, "_layouts/%s.html" % name))
                return None
            seen.add(name)
            chain.append(name)
            name = (self.layouts[name][0] or {}).get("layout")
        return chain

    def render_doc(self, doc):
        if doc.get("published") is False:
            return None
        rel = doc["path"]
        try:
            template = self.renderer.parse_liquid(doc["_body"], rel)
        except LiquidError as err:
            where, line = error_position(err, rel)
            self.issues.append(Issue("error", describe_error(err), where, line))
            return None
        self.renderer.audit(template, rel)
        chain = self.layout_chain(doc)
        if chain is None:
            return None
        layout = self.layouts[chain[0]][0] if chain else None
        body = self.renderer.render(template, rel, page=doc, content=None, layout=layout)
        return body, chain

    def excerpt(self, doc, content):
        if doc.get("excerpt"):
            return doc["excerpt"]
        if doc["collection"] is None:
            # Jekyll generates an excerpt only for posts and collection documents.
            return None
        html = content
        sep = str(self.config.get("excerpt_separator") or "\n\n")
        head = html.split(sep, 1)[0]
        return head

    def output_path(self, doc):
        return doc["_out"]

    # -- stylesheets and static files --------------------------------------
    def compile_sass(self):
        cfg = self.config.get("sass") or {}
        style = str(cfg.get("style") or "compact")
        sass_dir = self.root / str(cfg.get("sass_dir") or "_sass")
        source_path = self.root / "assets" / "css" / "main.scss"
        if not source_path.is_file():
            self.issues.append(Issue("error", "assets/css/main.scss not found"))
            return None
        data, body = split_front_matter(read_text(source_path))
        if data is not None:
            template = self.renderer.parse_liquid(body, "assets/css/main.scss")
            body = self.renderer.render(template, "assets/css/main.scss")
            if body is None:
                return None
        WORK_DIR.mkdir(parents=True, exist_ok=True)
        temp_source = WORK_DIR / "main.scss"
        with open(temp_source, "w", encoding="utf-8", newline="") as handle:
            handle.write(body)
        try:
            # precision 10 is what the GitHub Pages build uses for numbers.
            css = sass.compile(filename=str(temp_source), include_paths=[str(sass_dir)],
                               output_style=style, precision=10)
            return css.lstrip("\ufeff")
        except sass.CompileError as err:
            message = str(err).strip()
            m = re.search(r"main\.scss[:\s].*?(\d+)", message)
            self.issues.append(Issue("error", "SCSS error: %s" % message, "assets/css/main.scss",
                                     int(m.group(1)) if m else None))
            return None

    def is_excluded(self, rel):
        for pattern in self.config.get("exclude") or []:
            pattern = str(pattern)
            if fnmatch.fnmatch(rel, pattern) or fnmatch.fnmatch(Path(rel).name, pattern):
                return True
            if rel.startswith(pattern.rstrip("*") + "/") or rel == pattern:
                return True
        return False

    def copy_static(self, out):
        # Entries of `include` that start with "_" (such as _pages) hold pages,
        # they are rendered and must not be copied as static files.
        folders = ["assets", "images", "talkmap"] + [
            str(v) for v in self.config.get("include") or [] if not str(v).startswith(("_", "."))]
        singles = ["favicon.ico", "robots.txt", "CNAME"]
        copied = 0
        for name in dict.fromkeys(folders + singles):
            source = self.root / name
            if not source.exists():
                continue
            paths = sorted(source.rglob("*")) if source.is_dir() else [source]
            for path in paths:
                if not path.is_file():
                    continue
                rel = path.relative_to(self.root).as_posix()
                if path.suffix.lower() in (".scss", ".sass") or self.is_excluded(rel):
                    continue
                if rel.startswith("assets/js/_main.js"):
                    continue
                self.write(out, rel, path.read_bytes())
                copied += 1
        return copied

    def write(self, out, rel, payload):
        target = out / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        if isinstance(payload, bytes):
            with open(target, "wb") as handle:
                handle.write(payload)
        else:
            with open(target, "w", encoding="utf-8", newline="") as handle:
                handle.write(payload)
        self.written.append(rel.replace("\\", "/"))

    # -- whole build -------------------------------------------------------
    def build(self, out):
        self.written = []
        out.mkdir(parents=True, exist_ok=True)
        css = self.compile_sass()
        if css is not None:
            self.write(out, "assets/css/main.css", css)

        # Posts and collection documents first, then pages: the body of a page
        # (an archive, for example) lists posts with their excerpt, so the
        # content of the documents must exist before a page body is rendered.
        order = ([d for d in self.docs if d["collection"] is not None]
                 + [d for d in self.docs if d["collection"] is None])
        bodies = {}
        count = 0
        noticed = [False]

        def run(group):
            nonlocal count
            rendered = []
            for doc in group:
                if doc.get("published") is False:
                    continue
                result = self.render_doc(doc)
                if result is None or result[0] is None:
                    continue
                rendered.append((doc, result[0], result[1]))
            todo = [(doc, body) for doc, body, _ in rendered if doc["_convert"]]
            cleaned = [join_html_blocks(clean_kramdown(body)) for _, body in todo]
            if any(KRAMDOWN_IAL_RE.search(body) for _, body in todo) and not noticed[0]:
                noticed[0] = True
                self.issues.append(Issue(
                    "warning", "kramdown attribute lists ({: ...}) were removed from article "
                    "bodies; their styles (notices, table classes) are not reproduced"))
            converted = dict((id(doc), html) for (doc, _), html in zip(todo, markdown_batch(cleaned, self.issues)))
            for doc, body, chain in rendered:
                content = converted.get(id(doc), body)
                doc["content"] = content
                doc["excerpt"] = self.excerpt(doc, content)
                bodies[id(doc)] = chain
                count += 1

        run([d for d in order if d["collection"] is not None])
        run([d for d in order if d["collection"] is None])
        for doc in self.docs:
            if id(doc) not in bodies:
                continue
            chain = bodies[id(doc)]
            content = doc["content"]
            # Without lsi, Jekyll fills site.related_posts with the most recent
            # posts other than the current document.
            if doc.get("id") is not None:
                self.site["related_posts"] = [p for p in self.posts if p is not doc][:10]
            else:
                self.site["related_posts"] = []
            html = content
            failed = False
            for name in chain:
                layout_data, source = self.layouts[name]
                rel = "_layouts/%s.html" % name
                try:
                    template = self.renderer.parse_liquid(source, rel)
                except LiquidError as err:
                    where, line = error_position(err, rel)
                    self.issues.append(Issue("error", describe_error(err), where, line))
                    failed = True
                    break
                html = self.renderer.render(template, rel, content=html, layout=layout_data, page=doc)
                if html is None:
                    failed = True
                    break
            if failed:
                continue
            self.write(out, doc["_out"], html)
            self.write_redirects(out, doc)
        self.write_feed(out)
        self.write_sitemap(out)
        self.copy_static(out)
        return count

    def write_redirects(self, out, doc):
        targets = doc.get("redirect_from")
        if not targets:
            return
        if isinstance(targets, str):
            targets = [targets]
        target = str(self.site.get("url") or "").rstrip("/") + doc["url"]
        for old in targets:
            old = str(old)
            rel = old.lstrip("/")
            if rel.endswith("/"):
                rel += "index.html"
            elif not re.search(r"\.[^/]+$", rel):
                rel += ".html"
            page = (
                '<!DOCTYPE html>\n<html lang="en-US">\n  <meta charset="utf-8">\n'
                '  <title>Redirecting&hellip;</title>\n  <link rel="canonical" href="%s">\n'
                '  <meta http-equiv="refresh" content="0; url=%s">\n'
                '  <script>window.location.href = "%s";</script>\n</html>\n'
            ) % ((html_escape(target),) * 3)
            self.write(out, rel, page)

    def write_feed(self, out):
        url = str(self.site.get("url") or "").rstrip("/")
        title = html_escape(str(self.site.get("title") or ""))
        updated = max((p["_date"] for p in self.posts if p["_date"]), default=self.site["time"])
        rows = []
        for post in self.posts[:20]:
            link = url + post["url"]
            rows.append(
                ' <entry>\n  <title type="html">%s</title>\n  <link rel="alternate" type="text/html" href="%s"/>\n'
                '  <id>%s</id>\n  <published>%s</published>\n  <updated>%s</updated>\n'
                '  <content type="html">%s</content>\n </entry>\n'
                % (html_escape(str(post.get("title") or "")), html_escape(link), html_escape(link),
                   to_datetime(post["_date"]).isoformat(), to_datetime(post["_date"]).isoformat(),
                   html_escape(post.get("content") or "")))
        xml = (
            '<?xml version="1.0" encoding="utf-8"?>\n<feed xmlns="http://www.w3.org/2005/Atom">\n'
            ' <generator uri="https://jekyllrb.com/" version="3.9.0">Jekyll</generator>\n'
            ' <link rel="alternate" type="text/html" href="%s"/>\n <updated>%s</updated>\n'
            ' <title>%s</title>\n <subtitle>%s</subtitle>\n <id>%s</id>\n'
            ' <author>\n   <name>%s</name>\n </author>\n'
            '%s</feed>\n'
        ) % (html_escape(url), updated.isoformat(), title,
             html_escape(str(self.site.get("description") or "")), html_escape(url),
             html_escape(str((self.site.get("author") or {}).get("name") or "")), "".join(rows))
        self.write(out, "feed.xml", xml)

    def write_sitemap(self, out):
        url = str(self.site.get("url") or "").rstrip("/")
        rows = []
        for doc in self.docs:
            if doc.get("sitemap") is False or doc["_out"] not in self.written:
                continue
            rows.append(" <url>\n  <loc>%s%s</loc>\n  <lastmod>%s</lastmod>\n </url>\n"
                        % (html_escape(url), doc["url"],
                           doc["_date"].date().isoformat() if doc["_date"] else ""))
        xml = ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</urlset>\n'
               % "".join(rows))
        self.write(out, "sitemap.xml", xml)

    # -- lint --------------------------------------------------------------
    def lint(self, paths):
        checked = set()
        for given in paths:
            path = Path(given)
            if not path.is_absolute():
                path = self.root / path
            if path.is_dir():
                files = sorted(p for p in path.rglob("*") if p.is_file()
                               and p.suffix.lower() in HTML_EXTS + MARKDOWN_EXTS + (".liquid",))
            elif path.is_file():
                files = [path]
            else:
                self.issues.append(Issue("error", "no such file or directory", given))
                continue
            for file in files:
                rel = file.relative_to(self.root).as_posix() if self.root in file.parents else file.as_posix()
                try:
                    data, body = split_front_matter(read_text(file))
                except ValueError as err:
                    self.issues.append(Issue("error", str(err), rel))
                    continue
                if rel.startswith("_layouts/"):
                    first_layout = file.stem
                else:
                    first_layout = (data or {}).get("layout")
                    if first_layout is None and (rel.startswith("_posts/") or rel.startswith("_pages/")
                                                 or rel.split("/")[0] in [c and "_" + c for c in self.collections]):
                        first_layout = "single"
                self._lint_template(rel, body, checked)
                seen = set()
                while first_layout:
                    if first_layout not in self.layouts:
                        self.issues.append(Issue(
                            "warning", "layout '%s' does not exist (GitHub Pages falls back to 'default')"
                            % first_layout, rel))
                        first_layout = "default"
                        if first_layout not in self.layouts:
                            break
                    if first_layout in seen:
                        break
                    seen.add(first_layout)
                    ldata, source = self.layouts[first_layout]
                    self._lint_template("_layouts/%s.html" % first_layout, source, checked)
                    first_layout = (ldata or {}).get("layout")
        return len(checked)

    def _lint_template(self, rel, source, checked):
        if rel in checked:
            return
        checked.add(rel)
        try:
            template = self.renderer.parse_liquid(source, rel)
        except LiquidError as err:
            where, line = error_position(err, rel)
            self.issues.append(Issue("error", describe_error(err), where, line))
            return
        self.renderer.audit(template, rel)
        for node in self.renderer.walk(template.nodes):
            if isinstance(node, JekyllIncludeNode) and node.name[0] == "bare" and not node.name[1].startswith("{{"):
                found = self.renderer.find_include_file(node.name[1])
                if not found:
                    self.issues.append(Issue(
                        "error", "could not locate the included file '%s' in _includes/" % node.name[1],
                        rel, line_of(node.token)))
                    continue
                include_rel = "_includes/" + found[0]
                self._lint_template(include_rel, read_text(found[1]), checked)


# ---------------------------------------------------------------------------
# Output housekeeping, server and command line
# ---------------------------------------------------------------------------

def check_out_dir(out, root):
    out = out.resolve()
    root = root.resolve()
    if out == root or root in out.parents or out in root.parents:
        raise SystemExit("refusing to use an output directory inside the site (or vice versa): %s" % out)
    return out


def remove_stale(out):
    """Delete only the files written by an earlier run of this script."""
    manifest = out / MANIFEST_NAME
    if not manifest.is_file():
        return 0
    try:
        with open(manifest, "r", encoding="utf-8") as handle:
            old = json.load(handle)
    except ValueError:
        return 0
    removed = 0
    for rel in old:
        target = out / rel
        if target.is_file():
            target.unlink()
            removed += 1
        folder = target.parent
        while folder != out and folder.is_dir() and not any(folder.iterdir()):
            folder.rmdir()
            folder = folder.parent
    return removed


def prepare_out(out):
    out.mkdir(parents=True, exist_ok=True)
    return remove_stale(out)


class QuietHandler(SimpleHTTPRequestHandler):
    def log_message(self, fmt, *args):  # noqa: A003
        sys.stderr.write("  %s\n" % (fmt % args))


def serve(out, bind, port):
    handler = lambda *args, **kwargs: QuietHandler(*args, directory=str(out), **kwargs)  # noqa: E731
    try:
        server = ThreadingHTTPServer((bind, port), handler)
    except OSError as err:
        print("ERROR: cannot start the server on %s:%d (%s)" % (bind, port, err))
        return 2
    print("\nPreview server: http://%s:%d/  (Ctrl+C to stop)" % (bind, port))
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()
    return 0


def print_issues(issues):
    errors = [i for i in issues if i.level == "error"]
    warnings = [i for i in issues if i.level == "warning"]
    for issue in issues:
        print(issue)
    return len(errors), len(warnings)


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:  # noqa: BLE001
            pass

    default_root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="Render the Jekyll site locally without Ruby.")
    parser.add_argument("--root", default=str(default_root), help="site root directory")
    parser.add_argument("--out", default=str(DEFAULT_OUT), help="output directory")
    parser.add_argument("--serve", action="store_true", help="start a local static server after rendering")
    parser.add_argument("--port", type=int, default=4100)
    parser.add_argument("--bind", default="127.0.0.1")
    parser.add_argument("--url", metavar="ADDRESS",
                        help="address the pages use for the stylesheet and scripts "
                             "(default: the local server with --serve, otherwise the url of _config.yml)")
    parser.add_argument("--lint", nargs="+", metavar="FILE", help="only check Liquid/HTML syntax of these files")
    parser.add_argument("--sass", action="store_true", help="only compile the stylesheet")
    parser.add_argument("--allow-array-filters", action="store_true",
                        help="accept the push/pop/shift/unshift/concat filters (not available in Jekyll 3.x)")
    args = parser.parse_args(argv)

    # The pages take the stylesheet and the scripts from the site address. With --serve that
    # is the local server, so the freshly compiled stylesheet is shown instead of the live one.
    site_url = args.url
    if site_url is None and args.serve:
        host = "127.0.0.1" if args.bind in ("", "0.0.0.0", "::") else args.bind
        site_url = "http://[%s]:%d" % (host, args.port) if ":" in host else "http://%s:%d" % (host, args.port)

    root = Path(args.root).resolve()
    if not (root / "_config.yml").is_file():
        print("ERROR: %s does not contain _config.yml" % root)
        return 2
    issues = []
    started = datetime.datetime.now()

    if args.sass:
        site = Site(root, issues, args.allow_array_filters, site_url)
        site.load()
        out = check_out_dir(Path(args.out), root)
        prepare_out(out)
        css = site.compile_sass()
        if css is not None:
            site.written = []
            site.write(out, "assets/css/main.css", css)
        errors, warnings = print_issues(issues)
        print("Stylesheet: %d bytes -> %s" % (len(css.encode("utf-8")) if css else 0, out / "assets/css/main.css"))
        print("Finished in %.1f s: %d error(s), %d warning(s)" % (
            (datetime.datetime.now() - started).total_seconds(), errors, warnings))
        return 1 if errors else 0

    site = Site(root, issues, args.allow_array_filters, site_url)
    site.load()
    out = None
    if args.lint is not None:
        checked = site.lint(args.lint)
        errors, warnings = print_issues(issues)
        print("Lint: %d template(s) checked, %d error(s), %d warning(s)" % (checked, errors, warnings))
        return 1 if errors else 0

    out = check_out_dir(Path(args.out), root)
    prepare_out(out)
    pages = site.build(out)
    with open(out / MANIFEST_NAME, "w", encoding="utf-8") as handle:
        json.dump(site.written, handle)
    errors, warnings = print_issues(issues)
    print("Site: %d page(s)/document(s) written, %d post(s), %d collection(s) -> %s" % (
        pages, len(site.posts), len(site.collections), out))
    print("Finished in %.1f s: %d error(s), %d warning(s)" % (
        (datetime.datetime.now() - started).total_seconds(), errors, warnings))
    if args.serve:
        return serve(out, args.bind, args.port)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
