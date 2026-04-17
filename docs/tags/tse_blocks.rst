======================
TagScriptEngine Blocks
======================

-----------
Core Blocks
-----------

^^^^^^^^^^^^^^^^
Assignment Block
^^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.AssignmentBlock

^^^^^^^^^^^^
Random Block
^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.RandomBlock

^^^^^^^^^^
Math Block
^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.MathBlock

^^^^^^^^^^^
Range Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.RangeBlock

--------------
Control Blocks
--------------

^^^^^^^^
If Block
^^^^^^^^

.. autoclass:: TagScriptEngine.block.IfBlock

^^^^^^^^^^^
Break Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.BreakBlock

^^^^^^^^^
All Block
^^^^^^^^^

.. autoclass:: TagScriptEngine.block.AllBlock

^^^^^^^^^
Any Block
^^^^^^^^^

.. autoclass:: TagScriptEngine.block.AnyBlock

^^^^^^^^^^^^^^^^^
Fifty-fifty Block
^^^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.FiftyFiftyBlock

^^^^^^^^^^
Stop Block
^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.StopBlock

-------------
String Blocks
-------------

^^^^^^^^^^^^^^^
Replace Block
^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.ReplaceBlock

^^^^^^^^^^^^^^^
URLEncode Block
^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.URLEncodeBlock

^^^^^^^^^^
Join Block
^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.JoinBlock

-------------
Search Blocks
-------------

^^^^^^^^
In Block
^^^^^^^^

The ``in`` block checks if the parameter string is anywhere in the payload as a substring.

**Usage:** ``{in(<string>):<payload>}``

**Aliases:** ``None``

**Payload:** payload

**Parameter:** string

**Examples:** ::

    {in(apple pie):banana pie apple pie and other pie}
    # true
    {in(mute):How does it feel to be muted?}
    # true
    {in(a):How does it feel to be muted?}
    # false

^^^^^^^^^^^^^^
Contains Block
^^^^^^^^^^^^^^

The ``contains`` block strictly checks if the parameter is in the payload,
split by whitespace. This performs **exact** matching on whitespace-split words.
For example, ``food`` will **not** match ``food.`` (with trailing punctuation).

**Usage:** ``{contains(<string>):<payload>}``

**Aliases:** ``None``

**Payload:** payload

**Parameter:** string

**Examples:** ::

    {contains(mute):How does it feel to be muted?}
    # false
    {contains(muted?):How does it feel to be muted?}
    # true

^^^^^^^^^^^
Index Block
^^^^^^^^^^^

The ``index`` block finds the location/index of the parameter in the payload,
split by whitespace. If the parameter string is not found, it returns ``-1``.
This performs **exact** matching on whitespace-split words.

**Usage:** ``{index(<string>):<payload>}``

**Aliases:** ``None``

**Payload:** payload

**Parameter:** string

**Examples:** ::

    {index(food):I love to eat food. everyone does.}
    # -1 # because of the period. "food" != "food."
    {index(food):I love to eat food everyone does}
    # 4 # because "food" is the 4th word in the payload
    {index(love):I love to eat food}
    # 1 # because "love" is the 2nd word in the payload
    {index(pie):I love to eat food}
    # -1 # because "pie" is not in the payload

--------------------
Miscellaneous Blocks
--------------------

^^^^^^^^^^^^^^
Strftime Block
^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.StrfBlock

^^^^^^^^^^^^^^^
Substring Block
^^^^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.SubstringBlock

-----------------
Case Blocks
-----------------

^^^^^^^^^^^
Upper Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.UpperBlock

^^^^^^^^^^^
Lower Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.LowerBlock

-----------------
Counting Blocks
-----------------

^^^^^^^^^^^
Count Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.CountBlock

^^^^^^^^^^^^
Length Block
^^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.LengthBlock

-----------
List Blocks
-----------

^^^^^^^^^^
List Block
^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.ListBlock

^^^^^^^^^^^
Cycle Block
^^^^^^^^^^^

.. autoclass:: TagScriptEngine.block.CycleBlock

-----------------
Ordinal Block
-----------------

^^^^^^^
Ordinal
^^^^^^^

.. autoclass:: TagScriptEngine.block.OrdinalBlock
