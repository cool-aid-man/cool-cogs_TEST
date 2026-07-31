import datetime
from typing import Any, Callable, Final, List, NamedTuple, Optional, Set

from redbot.core import commands
from redbot.core.bot import Red

from ..objects import Tag

# Each row is a 4-line editor, so a page is about one screenful. Raise it per
# request with `?per_page=` (Pagination caps that at 100).
TAGS_PER_PAGE: Final[int] = 3


class SaveResult(NamedTuple):
    """Outcome of a dashboard save: a warning to show, or a summary of what changed."""

    warning: Optional[str] = None
    summary: str = ""


def dashboard_page(*args: Any, **kwargs: Any) -> Callable[[Any], Any]:
    def decorator(func: Callable) -> Callable[[Any], Any]:
        func.__dashboard_decorator_params__ = (args, kwargs)
        return func

    return decorator


def first_duplicate(values: List[str]) -> Optional[str]:
    seen: Set[str] = set()
    for value in values:
        if value in seen:
            return value
        seen.add(value)
    return None


def get_tags_cog(
    bot: Red,
    name: str,
    tagscript: str,
    *,
    guild_id: Optional[int],
    author_id: int,
    created_at: datetime.datetime,
) -> Tag:
    cog: Optional[commands.Cog] = bot.get_cog("Tags")
    return Tag(
        cog,
        name,
        tagscript,
        guild_id=guild_id,
        author_id=author_id,
        created_at=created_at,
    )


# `tagscript_limit` is supplied via the web_content dict rather than hardcoded:
# the JS-built row and the server-rendered field must agree with the wtforms
# Length validator, or a new tag is silently truncated by the browser.
#
# `original_name` is empty here and only here: a JS-built row is a brand new tag,
# and that empty value is what tells the save handler to create rather than rename.
# Server-rendered rows get theirs from `hidden_tag()`.
WEB_CONTENT: Final[
    str
] = """
    {{ tags_form|safe }}

    <script>
        var tag_index = {{ tags_form_length }} - 1;
        function createTag(element) {
            var newRow = document.createElement("div");
            newRow.classList.add("row", "mb-3");
            tag_index += 1;
            if (document.querySelectorAll("#third-party-content .row").length != 0) {
                var horizontal = '<hr class="horizontal dark" />\\n';
            } else {
                var horizontal = "";
            }
            newRow.innerHTML = horizontal + `
                <input id="tags_form_tags-${tag_index}-csrf_token" name="tags_form_tags-${tag_index}-csrf_token" type="hidden" value="{{ csrf_token() }}">
                <input id="tags_form_tags-${tag_index}-original_name" name="tags_form_tags-${tag_index}-original_name" type="hidden" value="">
                <div class="col-md-5">
                    <div class="form-group">
                        <input class="form-control form-control-default" id="tags_form_tags-${tag_index}-tag_name" maxlength="300" name="tags_form_tags-${tag_index}-tag_name" required type="text" value="" placeholder="Name">
                    </div>
                </div>
                <div class="col-md-7">
                    <div class="form-group">
                        <textarea class="form-control form-control-default markdown-text-area-field markdown-text-area-field-toolbar-disabled" id="tags_form_tags-${tag_index}-tagscript" maxlength="{{ tagscript_limit }}" name="tags_form_tags-${tag_index}-tagscript" required rows="4" placeholder="Script"></textarea>
                    </div>
                </div>
                <div class="col-md-12 d-flex justify-content-end align-items-center">
                    <a href="javascript:void(0);" onclick="this.parentElement.parentNode.remove();" class="text-danger mr-3"><i class="fa fa-minus-circle"></i> Delete Tag</a>
                </div>
            `
            element.parentNode.insertBefore(newRow, element);
            MarkdownField(document.getElementById(`tags_form_tags-${tag_index}-tagscript`));
            document.getElementById(`tags_form_tags-${tag_index}-tag_name`).focus();
        }
    </script>
"""
