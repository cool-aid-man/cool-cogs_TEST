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

.. autoclass:: tags.blocks.ComponentBlock

^^^^^^^^^^^^^^
Redirect Block
^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.RedirectBlock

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

^^^^^^^^^^^^^^^^^^
Command Info Block
^^^^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.RedCommandAdapter

    The ``{commandinfo}`` block reads a command's metadata and returns it as
    text. Unlike the :ref:`Command Block`, it does not run the command. The
    names ``c`` / ``com`` / ``command`` are taken by the Command Block, so this
    block uses ``commandinfo``. See the attribute list above.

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

.. autoclass:: tags.blocks.AllowedMentionsBlock
