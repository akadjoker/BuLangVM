JSON Module
===========

.. code-block:: bulang

   import json;

JSON serialization and deserialization.

Functions
---------

.. list-table::
   :widths: 20 25 55
   :header-rows: 1

   * - Function
     - Returns
     - Description
   * - ``json.parse(text)``
     - ``any``
     - Parse JSON string into BuLang values
   * - ``json.stringify(value)``
     - ``string``
     - Serialize BuLang value to JSON string

Examples
--------

.. code-block:: bulang

   import json;

   var data = json.parse("{\"name\": \"Alice\", \"age\": 30}");
   print(data.name);

   var obj = {
       title: "Test",
       count: 42,
       active: true
   };
   print(json.stringify(obj));

Supported Type Mapping
----------------------

.. list-table::
   :widths: 35 65
   :header-rows: 1

   * - BuLang
     - JSON
   * - ``nil``
     - ``null``
   * - ``bool``
     - ``boolean``
   * - ``int`` / ``double``
     - ``number``
   * - ``string``
     - ``string``
   * - ``array``
     - ``array``
   * - ``map``
     - ``object``
   * - ``set``
     - ``array``

Notes
-----

- Class instances serialize their public fields.
- Functions and most native runtime objects are not serializable.
- Circular references are not supported.
