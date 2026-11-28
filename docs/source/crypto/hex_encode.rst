hex.encode
==========

Encode a string to hexadecimal format.

Syntax
------

.. code-block:: bulang

   hex.encode(data)

Parameters
----------

``data`` : string
   The string to encode.

Returns
-------

string
   Hexadecimal encoded string (lowercase).

Example
-------

.. code-block:: bulang

   import hex;
   
   var hex = hex.encode("ABC");
   print(hex);  // "414243"
   
   var hex2 = hex.encode("Hello");
   print(hex2);  // "48656c6c6f"
