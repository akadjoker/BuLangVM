Set Type
========

BuLang includes a native set type for unique values.

Literal Syntax
--------------

.. code-block:: bulang

   var empty = ();
   var ids = (1, 2, 3, 4);
   var words = ("alpha", "beta", "gamma");

.. note::

   ``()`` is an empty set.
   ``(expr)`` is grouping.
   ``(a, b, c)`` is a set literal.

Available Operations
--------------------

.. list-table::
   :widths: 20 20 60
   :header-rows: 1

   * - Method / Function
     - Returns
     - Description
   * - ``set.add(value)``
     - ``int`` or receiver-specific value
     - Insert value if it does not already exist
   * - ``set.has(value)``
     - ``bool``
     - Check membership
   * - ``set.remove(value)``
     - implementation-defined
     - Remove value if present
   * - ``set.clear()``
     - implementation-defined
     - Remove all values
   * - ``set.values()``
     - ``array``
     - Return set contents as array
   * - ``len(set)``
     - ``int``
     - Number of elements

Examples
--------

.. code-block:: bulang

   var s = (1, 2, 2, 3);
   print(len(s));      // 3
   print(s.has(2));    // true

   s.add(4);
   s.remove(1);

   var values = s.values();
   print(values.length());

JSON Notes
----------

When serialized through ``json.stringify()``, sets are emitted as JSON arrays.
