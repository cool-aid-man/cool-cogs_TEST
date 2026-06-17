"""
MIT License

Copyright (c) 2020-2023 PhenoM4n4n
Copyright (c) 2023-2026 japandotorg
Copyright (c) 2026-present cool-aid-man

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""

from typing import Any, ClassVar, Dict, List, Optional, Tuple

from TagScriptEngine import Block, Context

# Discord components v2 text limit (total across all text displays when the
# IS_COMPONENTS_V2 flag is set on the message).
TEXT_LIMIT: int = 4000

# Per-attribute markdown prefixes applied to a TextDisplay.
TEXT_PREFIXES: Dict[str, str] = {
    "text": "",
    "header": "# ",
    "title": "## ",
    "subtitle": "### ",
    "subtext": "-# ",
}

# Separator spacing keywords -> (visible, large)
SEPARATOR_KEYWORDS: Dict[str, Tuple[bool, bool]] = {
    "": (True, False),
    "small": (True, False),
    "large": (True, True),
    "big": (True, True),
    "hidden": (False, False),
    "invisible": (False, False),
    "blank": (False, False),
}


class ComponentBlock(Block):
    """
    The component block builds a `Components V2 <https://discord.com/developers/docs/components/reference>`_
    message in the tag response. It is the text-only counterpart of the embed
    block: it accepts manual attributes that are accumulated, in order, into a
    single layout.

    .. important::
        - A Components V2 message **cannot** be combined with a normal embed
          (``{embed}``). If both are used, the component layout wins and the
          embed is dropped.
        - Any plain text output from the tag is folded in as the first text
          block of the layout so it is never lost.
        - The combined text across all blocks must not exceed 4000 characters.

    By default the text blocks render plainly. Wrapping them in a **container**
    gives the framed, embed-like look. The frame can be enabled with or without
    a colour:

    *   ``container`` (aliases ``box``, ``frame``) - wraps the whole layout in a
        framed container. The payload optionally accepts a colour, e.g.
        ``{component(container):#5865F2}``, to add an embed-like accent bar.
    *   ``color`` / ``colour`` - sets the accent bar colour and implies the
        container frame.

    The following attributes can be set manually:

    *   ``text`` - a markdown text block (repeatable).
    *   ``header`` - a text block prefixed with ``#`` (large heading).
    *   ``title`` - a text block prefixed with ``##``.
    *   ``subtitle`` - a text block prefixed with ``###``.
    *   ``subtext`` - a text block prefixed with ``-#`` (small grey text).
    *   ``separator`` - inserts a divider. The payload optionally accepts
        ``large`` (more spacing) or ``hidden`` (spacing only, no line).
    *   ``thumbnail`` - attaches a thumbnail image to the most recent text
        block, turning it into a section.
    *   ``image`` - adds an image to a media gallery (repeatable).

    Blocks are processed in **order**, so the order of the attribute blocks is
    the order they appear in the message.

    **Usage:** ``{component(<attribute>):<value>}``

    **Aliases:** ``cv2``, ``c2``

    **Payload:** value

    **Parameter:** attribute

    **Examples:** ::

        Framed with an accent bar:
        {component(color):#5865F2}
        {component(header):Server Rules}
        {component(text):Please read these **carefully**.}
        {component(separator)}
        {component(text):1. Be respectful.}
        {component(subtext):Last updated today.}

        Framed with no colour:
        {component(container)}
        {component(text):This shows up boxed, like an embed without the bar.}

        Plain text, no frame:
        {component(text):Just some text, no box around it.}
    """

    ACCEPTED_NAMES: ClassVar[Tuple[str, ...]] = ("component", "cv2", "c2")

    TEXT_ATTRIBUTES: ClassVar[Tuple[str, ...]] = tuple(TEXT_PREFIXES)
    OTHER_ATTRIBUTES: ClassVar[Tuple[str, ...]] = (
        "container",
        "box",
        "frame",
        "color",
        "colour",
        "separator",
        "thumbnail",
        "image",
    )

    @classmethod
    def will_accept(cls, ctx: Context) -> bool:
        if not super().will_accept(ctx):
            return False
        param = (ctx.verb.parameter or "").lower()
        return param in cls.TEXT_ATTRIBUTES or param in cls.OTHER_ATTRIBUTES

    @staticmethod
    def _get_layout(ctx: Context) -> Dict[str, Any]:
        layout: Optional[Dict[str, Any]] = ctx.response.actions.get("components_v2")
        if layout is None:
            layout = {"framed": False, "accent_color": None, "items": []}
            ctx.response.actions["components_v2"] = layout
        return layout

    @staticmethod
    def _total_text(layout: Dict[str, Any]) -> int:
        total = 0
        for item in layout["items"]:
            if item["type"] in ("text", "section"):
                total += len(item["content"])
        return total

    def process(self, ctx: Context) -> Optional[str]:
        attribute = (ctx.verb.parameter or "").lower()
        payload = ctx.verb.payload
        layout = self._get_layout(ctx)

        if attribute in TEXT_PREFIXES:
            if payload is None:
                return None
            content = f"{TEXT_PREFIXES[attribute]}{payload}"
            if self._total_text(layout) + len(content) > TEXT_LIMIT:
                return f"`MAX COMPONENT TEXT LENGTH REACHED ({TEXT_LIMIT})`"
            layout["items"].append({"type": "text", "content": content})
            return ""

        if attribute in ("container", "box", "frame"):
            layout["framed"] = True
            if payload:
                color = self._parse_color(payload)
                if color is None:
                    return f"Component Parse Error: invalid colour `{payload}`"
                layout["accent_color"] = color
            return ""

        if attribute in ("color", "colour"):
            if not payload:
                return None
            color = self._parse_color(payload)
            if color is None:
                return f"Component Parse Error: invalid colour `{payload}`"
            # A colour can only be shown via a container, so it implies framing.
            layout["framed"] = True
            layout["accent_color"] = color
            return ""

        if attribute == "separator":
            keyword = (payload or "").strip().lower()
            visible, large = SEPARATOR_KEYWORDS.get(keyword, (True, False))
            layout["items"].append(
                {"type": "separator", "visible": visible, "large": large}
            )
            return ""

        if attribute == "thumbnail":
            if not payload:
                return None
            # Attach to the most recent text block, converting it to a section.
            for item in reversed(layout["items"]):
                if item["type"] == "text":
                    item["type"] = "section"
                    item["thumbnail"] = payload
                    break
            else:
                layout["items"].append(
                    {"type": "section", "content": "", "thumbnail": payload}
                )
            return ""

        if attribute == "image":
            if not payload:
                return None
            for item in layout["items"]:
                if item["type"] == "gallery":
                    if len(item["urls"]) < 10:
                        item["urls"].append(payload)
                    break
            else:
                layout["items"].append({"type": "gallery", "urls": [payload]})
            return ""

        return None

    @staticmethod
    def _parse_color(argument: str) -> Optional[int]:
        arg = argument.strip().replace("0x", "").lstrip("#").lower()
        try:
            value = int(arg, base=16)
        except ValueError:
            return None
        if not (0 <= value <= 0xFFFFFF):
            return None
        return value
