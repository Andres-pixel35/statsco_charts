import re
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from highlight_text import HighlightText, fig_text
from highlight_text.htext import HighlightRow
from matplotlib.offsetbox import AnnotationBbox, OffsetImage
from matplotlib.text import Annotation, OffsetFrom

LOGO_PATH = Path(__file__).parent / "logo/logo.png"

NAVY = "#0F2F56"
ACCENT = "#4a90e2"
WARM_GRAY = "#8C8579"
LEFT = 0.06  # side margin (figure fraction): text starts at LEFT and wraps at 1 - LEFT
TITLE_STYLE = {"fontsize": 17, "fontweight": "bold", "color": NAVY}
SUBTITLE_STYLE = {"fontsize": 8.5, "color": NAVY}


def _words(line, first):
    """Split a line into words, each a list of (text, highlight index or None) pieces."""
    words, n = [[]], first
    for piece in re.split(r"(<[^>]*>)", line):
        idx = None
        if piece.startswith("<"):
            piece, idx, n = piece[1:-1], n, n + 1
        for j, part in enumerate(piece.split(" ")):
            if j:
                words.append([])
            if part:
                words[-1].append((part, idx))
    return [w for w in words if w], n


def _markup(words, highlights):
    """Rebuild one row's <markup> and its highlight dicts; a highlight split across rows reopens."""
    s, used, cur = "", [], None
    for i, word in enumerate(words):
        for j, (part, idx) in enumerate(word):
            sep = " " if i and not j else ""
            if idx != cur:
                s += (">" if cur is not None else "") + sep
                sep = ""
                if idx is not None:
                    s += "<"
                    used.append(highlights[idx])
                cur = idx
            s += sep + part
    return s + (">" if cur is not None else ""), used


def _wrap(fig, text, highlights, style):
    """Break text into rows that fit between the side margins; a manual \\n still forces a break."""
    renderer = fig.canvas.get_renderer()
    max_width = (1 - 2 * LEFT) * fig.bbox.width

    def width(words):
        s, used = _markup(words, highlights)
        # measured with the class that draws the row, so bold/highlighted words get their real width
        box = HighlightRow(s, highlight_textprops=used, **style)._hpacker
        box.set_figure(fig)
        return box.get_bbox(renderer).width

    rows, n = [], 0
    for line in text.split("\n"):
        words, n = _words(line, n)
        row = []
        for word in words:
            if row and width(row + [word]) > max_width:
                rows.append(row)
                row = []
            row.append(word)
        rows.append(row)
    parts = [_markup(row, highlights) for row in rows]
    return "\n".join(s for s, _ in parts), [h for _, used in parts for h in used]


def add_title(fig, title, subtitle="", highlights=None):
    """Title at the top-left with the subtitle right below it. Mark highlights as <word>.

    Lines wrap automatically at the right margin (1 - LEFT); a \\n forces an extra break.

    highlights: one dict per <word>, title first then subtitle,
    e.g. [{"color": ACCENT}, {"fontweight": "bold"}]. Default: every <word> in ACCENT.
    """
    n_title = title.count("<")
    if highlights is None:
        highlights = [{"color": ACCENT}] * (n_title + subtitle.count("<"))

    title, title_hl = _wrap(fig, title, highlights[:n_title], TITLE_STYLE)
    head = fig_text(x=LEFT, y=0.955, s=title, highlight_textprops=title_hl,
                    **TITLE_STYLE, vsep=6, fig=fig, annotationbbox_kw={"pad": 0})
    if not subtitle:
        return head, None
    # anchored to the title's bottom-left, so a longer title pushes the subtitle down
    subtitle, sub_hl = _wrap(fig, subtitle, highlights[n_title:], SUBTITLE_STYLE)
    sub = HighlightText(x=0, y=0, s=subtitle, highlight_textprops=sub_hl,
                        **SUBTITLE_STYLE, vsep=3, fig=fig,
                        annotationbbox_kw={"pad": 0, "xybox": (0, -16),
                                           "boxcoords": OffsetFrom(head.annotation_bbox, (0, 0))})
    return head, sub


def add_source(text, logo):
    """Source note at the left margin, vertically centered on the logo from add_logo."""
    fig = logo.get_figure()
    # transFigure, not "figure fraction": only the transform follows bbox_inches="tight" crops
    note = Annotation(text, xy=(LEFT, 0.5), xycoords=(fig.transFigure, logo),
                      ha="left", va="center", fontsize=7, color=WARM_GRAY)
    fig.add_artist(note)
    return note


def add_logo(x_ref, y_ref, gap=6, zoom=0.3):
    """Place the logo's top-right corner at x_ref's right edge, `gap` points below y_ref.

    x_ref / y_ref: any artist (Text, Axes, Figure), e.g. a header text and ax.xaxis.label.
    """
    logo = plt.imread(LOGO_PATH)
    rows, cols = np.nonzero(logo[..., 3])  # trim transparent padding so edges align
    logo = logo[rows.min():rows.max() + 1, cols.min():cols.max() + 1]

    ab = AnnotationBbox(OffsetImage(logo, zoom=zoom), xy=(1, 0),
                        xycoords=(x_ref, y_ref),
                        xybox=(0, -gap), boxcoords="offset points",
                        box_alignment=(1, 1), frameon=False, pad=0)
    y_ref.get_figure().add_artist(ab)
    return ab
