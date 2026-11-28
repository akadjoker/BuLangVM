Crypto and Encoding Modules
===========================

Encoding, hashing, and UUID helpers are exposed as separate modules.

.. code-block:: bulang

   import base64;
   import hex;
   import hash;
   import uuid;

Base64 Encoding
---------------

Encode/decode data in Base64 format.

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Function
     - Description
   * - ``base64.encode``
     - Encode string to Base64
   * - ``base64.decode``
     - Decode Base64 to string

.. toctree::
   :hidden:
   
   base64_encode
   base64_decode

Hex Encoding
------------

Encode/decode data in hexadecimal format.

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Function
     - Description
   * - ``hex.encode``
     - Encode string to hexadecimal
   * - ``hex.decode``
     - Decode hexadecimal to string

.. toctree::
   :hidden:
   
   hex_encode
   hex_decode

Hash Functions
--------------

Generate cryptographic hashes.

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Function
     - Description
   * - ``hash.md5``
     - Calculate MD5 hash (128-bit)
   * - ``hash.sha256``
     - Calculate SHA-256 hash (256-bit)

.. toctree::
   :hidden:
   
   md5
   sha256

UUID Generation
---------------

Generate unique identifiers.

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Function
     - Description
   * - ``uuid.v4``
     - Generate UUID v4 string

.. toctree::
   :hidden:
   
   uuid

Examples
--------

**Base64 Encoding:**

.. code-block:: bulang

   import base64;

   var encoded = base64.encode("Hello World");
   print(encoded);  // "SGVsbG8gV29ybGQ="
   
   var decoded = base64.decode(encoded);
   print(decoded);  // "Hello World"

**Hex Encoding:**

.. code-block:: bulang

   import hex;

   var hex = hex.encode("ABC");
   print(hex);  // "414243"
   
   var text = hex.decode(hex);
   print(text);  // "ABC"

**Hashing:**

.. code-block:: bulang

   import hash;

   var h1 = hash.md5("password");
   var h3 = hash.sha256("password");

**UUID Generation:**

.. code-block:: bulang

   import uuid;

   var id = uuid.v4();
   print(id);  // "550e8400-e29b-41d4-a716-446655440000"
