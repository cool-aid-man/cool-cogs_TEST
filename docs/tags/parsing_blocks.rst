==============
Parsing Blocks
==============

Parsing blocks interact with the tag invocation and affect the tag's
output in Discord.

------------------
Restriction Blocks
------------------

The following blocks allow for restriction of tags behind roles or
channels, or setting tag cooldowns.

^^^^^^^^^^^^^
Require Block
^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.RequireBlock

^^^^^^^^^^^^^^^
Blacklist Block
^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.BlacklistBlock

^^^^^^^^^^^^^^
Cooldown Block
^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.CooldownBlock

--------------
Message Blocks
--------------

Message blocks modify the tag's output.

^^^^^^^^^^^
Embed Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.EmbedBlock

^^^^^^^^^^^^^^^
Component Block
^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.ComponentBlock

^^^^^^^^^^^^^^
Redirect Block
^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.RedirectBlock

.. note::
    ``{redirect}`` moves only the tag's own message, never the output of its
    ``{c:}`` commands. A command runs in the channel the tag was used in unless
    it names another one: ``{c(#logs):...}``. See the note under :ref:`Command Block`.

    - ``{redirect(reply)}`` sends only the tag's message as a reply; ``{reply}``
      also makes each command answer as a reply.
    - ``{silent}`` hides what the commands send.
    - The channel can be a text, announcement, voice or stage channel, or a
      thread. If the bot can't post there, the message goes to the channel the
      tag was used in.

^^^^^^^^^^^^
Delete Block
^^^^^^^^^^^^

.. autoclass:: tags.blocks.DeleteBlock

^^^^^^^^^^^^^^
React Block
^^^^^^^^^^^^^^

.. autoclass:: tags.blocks.ReactBlock

--------------
Utility Blocks
--------------

The following utility blocks extend the power of tags that interface
with bot commands.

^^^^^^^^^^^^^
Command Block
^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.CommandBlock

.. note::
    Without a channel, a command runs in the channel the tag was used in, even
    when the tag has a ``{redirect}``. With one, ``{c(#logs):botutils elog}``
    runs there as if the member had typed it in #logs:

    - The channel is a mention, an ID, ``#name`` or a name, in the same server:
      a text, announcement, voice or stage channel, or a thread. It can come
      from other blocks, like ``{c({args(1)}):...}``.
    - The command checks the member's permissions in that channel, so a member
      who can't use a mod command in #logs can't use it there through a tag
      either, unless the tag has an ``{override}``.
    - What the command posts goes to that channel, without replying to anyone:
      a reply can't point at a message in another channel.
    - Anything the command does to "its message", like Red's ✅, still lands on
      the message the tag was used with.
    - If a command waits for an answer, like a menu or a "yes", the member
      answers in that channel.
    - If the channel can't be found, can't hold messages, the bot can't post
      there or ignores commands there, that command is skipped and the tag says
      so where it was used. The tag's other commands still run.

^^^^^^^^^^^
Sleep Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.SleepBlock

^^^^^^^^^^^^^^^^^^
Command Info Block
^^^^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.RedCommandAdapter

^^^^^^^^^^^^^^
Override Block
^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.OverrideBlock

^^^^^^^^^^^^
Silent Block
^^^^^^^^^^^^

.. autoclass:: tags.blocks.SilentBlock

^^^^^^^^^^^
Reply Block
^^^^^^^^^^^

.. autoclass:: tags.blocks.ReplyBlock

^^^^^^^^^^^^^^^^^^^^^^
Allowed Mentions Block
^^^^^^^^^^^^^^^^^^^^^^

.. Lives in the engine, not the cog - the cog's duplicate copy was removed.
.. autoclass:: TagScriptEngine.AllowedMentionsBlock
