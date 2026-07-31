import datetime
from typing import Any, Dict, List, Optional, Set, Tuple

import discord
from redbot.core import commands

from ..abc import MixinMeta
from ..converters import TagScriptConverter
from ..errors import TagError
from ..objects import Tag
from .utils import WEB_CONTENT, dashboard_page, get_tags_cog


class DashboardMixin(MixinMeta):
    @commands.Cog.listener()
    async def on_dashboard_cog_add(self, dashboard_cog: commands.Cog):
        dashboard_cog.rpc.third_parties_handler.add_third_party(self)

    @staticmethod
    def first_duplicate(values: List[str]) -> Optional[str]:
        seen: Set[str] = set()
        for value in values:
            if value in seen:
                return value
            seen.add(value)
        return None

    def tag_name_conflict(self, guild: Optional[discord.Guild], tag_name: str) -> Optional[str]:
        """
        Repeat the `TagName` converter's checks for a name the dashboard is about
        to claim - the dashboard builds its own form and never runs converters.
        Scope matches the commands: guild pages ignore global tags, the global
        page ignores guild tags.
        """
        if self.bot.get_command(tag_name) is not None:
            return f"`{tag_name}` is already a registered command."
        if guild is not None:
            tag: Optional[Tag] = self.get_tag(guild, tag_name, check_global=False)
        else:
            tag = self.get_tag(None, tag_name, global_priority=True)
        if tag is not None:
            return f"`{tag_name}` is already a registered tag or alias."
        return None

    async def save_dashboard_tags(
        self,
        user: discord.User,
        guild: Optional[discord.Guild],
        tags_form: Any,
        existing_tags: Dict[str, Tag],
    ) -> Optional[str]:
        """
        Resolve and check the whole submission, then apply it. Returns a warning to
        show the user, or None on success.

        Two passes on purpose: a check that runs mid-write isn't a check. The old
        single loop wrote tags to config one at a time and returned on the first
        failure, leaving the save half-applied and skipping the deletions entirely.
        """
        rows: List[Tuple[Optional[str], str, str]] = [
            (row.original_name.data or None, row.tag_name.data, row.tagscript.data)
            for row in tags_form.tags
        ]
        renames: List[Tuple[Tag, str]] = []
        edits: List[Tuple[Tag, str]] = []
        creations: List[Tuple[str, str]] = []
        handled: Set[str] = set()
        for original_name, tag_name, tagscript in rows:
            tag = existing_tags.get(original_name) if original_name else None
            if tag is None:
                creations.append((tag_name, tagscript))
                continue
            handled.add(original_name)
            if tag_name != original_name:
                if conflict := self.tag_name_conflict(guild, tag_name):
                    return f"{conflict} `{original_name}` was not renamed, and nothing was saved."
                renames.append((tag, tag_name))
            if tagscript != tag.tagscript:
                edits.append((tag, tagscript))
        deletions: List[Tag] = [tag for name, tag in existing_tags.items() if name not in handled]

        # After the loop, not before: a rename onto a live tag also duplicates that
        # tag's own row, and the conflict is the reason the user needs. The old dict
        # comprehension dropped one of a duplicate pair without a word.
        for values, message in (
            ([name for _, name, _ in rows], "Two rows are named `{}`, so nothing was saved."),
            (
                [old for old, _, _ in rows if old],
                "`{}` was submitted in two rows, so nothing was saved.",
            ),
        ):
            if duplicate := self.first_duplicate(values):
                return message.format(duplicate)

        # The global page is owner-only; the guild page also admits mods, who don't
        # necessarily have Manage Server.
        member = guild.get_member(user.id) if guild is not None else None
        manage_guild = (
            guild is None
            or user.id in self.bot.owner_ids
            or (member is not None and member.guild_permissions.manage_guild)
        )
        try:
            if (adding := len(creations) - len(deletions)) > 0:
                await self.validate_tag_count(guild, adding=adding)
            # The form's TagScriptConverter never runs (see the comment on the field),
            # so the checks it stands for are made here instead.
            for tagscript in [script for _, script in creations] + [script for _, script in edits]:
                actions = await self.check_tagscript(tagscript)
                self.check_tagscript_permissions(actions, manage_guild=manage_guild)
        except TagError as error:
            return f"{error} Nothing was saved."

        # Nothing above this line writes anything.
        for tag, new_name in renames:
            await tag.rename(new_name)
        for tag, tagscript in edits:
            await tag.edit_tagscript(tagscript)
        # Deletions before creations, so a name freed by either a rename or a
        # deletion is available to a new row in the same save.
        for tag in deletions:
            await tag.delete()
        for tag_name, tagscript in creations:
            tag = get_tags_cog(
                self.bot,
                tag_name,
                tagscript,
                guild_id=guild.id if guild is not None else None,
                author_id=user.id,
                created_at=datetime.datetime.now(tz=datetime.timezone.utc),
            )
            await tag.initialize()
        return None

    async def get_dashboard_page(
        self, user: discord.User, guild: Optional[discord.Guild], **kwargs: Any
    ) -> Dict[str, Any]:
        import wtforms
        from markupsafe import Markup

        from ..core import TAGSCRIPT_LIMIT

        class MarkdownTextAreaField(wtforms.TextAreaField):
            def __call__(
                self,
                disable_toolbar: bool = False,
                **kwargs: Any,
            ) -> Markup:
                if "class" not in kwargs:
                    kwargs["class"] = "markdown-text-area-field"
                else:
                    kwargs["class"] += " markdown-text-area-field"
                if disable_toolbar:
                    kwargs["class"] += " markdown-text-area-field-toolbar-disabled"
                return super().__call__(**kwargs)

        class TagForm(kwargs["Form"]):
            # Rendered by the row's `hidden_tag()`, and carries the name the row was
            # rendered with: a row has no other identity, so without this a changed
            # `tag_name` is indistinguishable from a delete plus a create.
            original_name: wtforms.HiddenField = wtforms.HiddenField()
            tag_name: wtforms.StringField = wtforms.StringField(
                "Name",
                validators=[
                    wtforms.validators.InputRequired(),
                    wtforms.validators.Regexp(r"^[^\s]+$"),
                    wtforms.validators.Length(max=300),
                ],
            )
            tagscript: MarkdownTextAreaField = MarkdownTextAreaField(
                "Script",
                validators=[
                    wtforms.validators.InputRequired(),
                    wtforms.validators.Length(max=TAGSCRIPT_LIMIT),
                    # Declarative only: Dashboard's validate_dpy_converters walks the
                    # top-level form, so it never reaches a nested FormField's
                    # validators. save_dashboard_tags runs the real checks.
                    kwargs["DpyObjectConverter"](TagScriptConverter),
                ],
            )

        class TagsForm(kwargs["Form"]):
            tags = wtforms.FieldList(wtforms.FormField(TagForm))
            submit: wtforms.SubmitField = wtforms.SubmitField("Save Modifications")

            def __init__(self, tags: Dict[str, str]) -> None:
                super().__init__(prefix="tags_form_")
                for name, tagscript in tags.items():
                    self.tags.append_entry(
                        {
                            "original_name": name,
                            "tag_name": name,
                            "tagscript": tagscript,
                        }
                    )
                self.tags.default = [
                    entry for entry in self.tags.entries if entry.csrf_token.data is None
                ]
                self.tags.entries = [
                    entry for entry in self.tags.entries if entry.csrf_token.data is not None
                ]

        # The cache maps aliases to the same Tag object as the real name; key by
        # tag.name only, otherwise the deletion loop below would see alias keys
        # missing from the form and delete perfectly healthy tags.
        if guild is not None:
            # .get, not [] - guild_tag_cache is a defaultdict, and indexing it on
            # a read creates an empty entry for every guild whose page is opened.
            cache = self.guild_tag_cache.get(guild.id, {})
        else:
            cache = self.global_tag_cache
        existing_tags: Dict[str, Tag] = {tag.name: tag for tag in cache.values()}
        tags_form: TagsForm = TagsForm(
            {
                tag.name: tag.tagscript
                for tag in sorted(existing_tags.values(), key=lambda tag: tag.name)
            }
        )
        notifications: List[Dict[str, str]] = []
        if tags_form.validate_on_submit() and await tags_form.validate_dpy_converters():
            warning: Optional[str] = await self.save_dashboard_tags(
                user, guild, tags_form, existing_tags
            )
            if warning is None:
                return {
                    "status": 0,
                    "notifications": [
                        {
                            "message": "Successfully saved the modifications.",
                            "category": "success",
                        }
                    ],
                    "redirect_url": kwargs["request_url"],
                }
            # Fall through and render the page with the warning. `status: 1` is
            # Dashboard's error-page signal and needs an error_code to render, so
            # returning it with only a notification dumps raw JSON to the browser.
            notifications.append({"message": warning, "category": "warning"})

        html_form: List[str] = [
            "<form action='' method='POST' role='form' enctype='multipart/form-data'>",
            f"    {tags_form.hidden_tag()}",
        ]

        for i, tag_form in enumerate(tags_form.tags.default):
            html_form.append("    <div class='row mb-3'>")
            if i > 0:
                html_form.append("        <hr class='horizontal dark' />")
            # maxlength on the script field too, so an existing row gives the
            # browser the same limit the JS-built row and the validator use.
            tag_form.tag_name.render_kw, tag_form.tagscript.render_kw = {
                "class": "form-control form-control-default",
            }, {
                "class": "form-control form-control-default",
                "maxlength": TAGSCRIPT_LIMIT,
            }
            html_form.extend(
                [
                    f"        {tag_form.hidden_tag()}",
                    "        <div class='col-md-5'>",
                    "            <div class='form-group'>",
                    f"                {tag_form.tag_name(placeholder='Name')}",
                    "            </div>",
                    "        </div>",
                    "        <div class='col-md-7'>",
                    "            <div class='form-group'>",
                    f"                {tag_form.tagscript(rows=4, disable_toolbar=True, placeholder='Script')}",
                    "            </div>",
                    "        </div>",
                    "        <div class='col-md-12 d-flex justify-content-end align-items-center'>",
                    "            <a href='javascript:void(0);' onclick='this.parentElement.parentNode.remove();' class='text-danger mr-3'><i class='fa fa-minus-circle'></i> Delete Tag</a>",
                    "        </div>",
                    "    </div>",
                ]
            )
        tags_form.submit.render_kw = {
            "class": "btn mb-0 bg-gradient-success btn-md w-100 my-4 mb-2"
        }
        html_form.extend(
            [
                "    <a href='javascript:void(0);' onclick='createTag(this);' class='text-success mr-3'><i class='fa fa-plus-circle'></i> Create Tag</a>"
                "    <div class='text-center'>"
                f"        {tags_form.submit()}",
                "    </div>",
                "</form>",
            ]
        )
        tags_form_str: Markup = Markup("\n".join(html_form))

        return {
            "status": 0,
            "notifications": notifications,
            "web_content": {
                "source": WEB_CONTENT,
                "tags_form": tags_form_str,
                "tags_form_length": len(tags_form.tags.default),
                "tagscript_limit": TAGSCRIPT_LIMIT,
            },
        }

    @dashboard_page(
        name=None,
        description="Manage Global Tags.",
        is_owner=True,
        methods=("GET", "POST"),
    )
    async def dashboard_global_page(self, user: discord.User, **kwargs: Any) -> Dict[str, Any]:
        if user.id not in self.bot.owner_ids:
            return {
                "status": 1,
            }
        return await self.get_dashboard_page(user=user, guild=None, **kwargs)

    @dashboard_page(
        name="guild",
        description="Manage Guild Tags.",
        methods=("GET", "POST"),
    )
    async def dashboard_guild_page(
        self, user: discord.User, guild: discord.Guild, **kwargs: Any
    ) -> Dict[str, Any]:
        member: Optional[discord.Member] = guild.get_member(user.id)
        if user.id not in self.bot.owner_ids and (
            member is None
            or not (await self.bot.is_mod(member) or member.guild_permissions.manage_guild)
        ):
            return {
                "status": 1,
            }
        return await self.get_dashboard_page(user=user, guild=guild, **kwargs)
