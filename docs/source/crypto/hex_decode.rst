hex.decode
==========

Decode a hexadecimal encoded string.

Syntax
------

.. code-block:: bulang

   hex.decode(hex)

Parameters
----------

``hex`` : string
   The hexadecimal string to decode.

Returns
-------

string
   Decoded string.

Example
-------

.. code-block:: bulang

   import hex;
   
   var text = hex.decode("414243");
   print(text);  // "ABC"
   
   var hello = hex.decode("48656c6c6f");
   print(hello);  // "Hello"
