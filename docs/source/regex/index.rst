Regex Module
============

.. code-block:: bulang

   import regex;

Regular expression matching and replacement.

Functions
---------

.. list-table::
   :widths: 20 20 60
   :header-rows: 1

   * - Function
     - Returns
     - Description
   * - ``regex.match(pattern, text)``
     - ``bool``
     - Test whether the whole string matches
   * - ``regex.search(pattern, text)``
     - ``bool``
     - Test whether pattern appears anywhere in text
   * - ``regex.replace(pattern, replacement, text)``
     - ``string``
     - Replace all matches
   * - ``regex.findall(pattern, text)``
     - ``array``
     - Return all matches

Examples
--------

.. code-block:: bulang

   import regex;

   var isEmail = regex.match("^[\\w.]+@[\\w.]+$", "test@example.com");
   var found = regex.search("\\d+\\.\\d+", "Price: $42.99");
   var clean = regex.replace("\\s+", " ", "hello   world");
   var numbers = regex.findall("\\d+", "a1b2c3d4");

Pattern Notes
-------------

- Uses regular expression syntax compatible with the runtime implementation.
- Escape backslashes inside string literals: ``"\\d+"``.
- ``match()`` checks the whole string.
- ``search()`` checks for occurrence anywhere in the string.
