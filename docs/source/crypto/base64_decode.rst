base64.decode
=============

Decode a Base64 encoded string.

Syntax
------

.. code-block:: bulang

   base64.decode(encoded)

Parameters
----------

``encoded`` : string
   The Base64 encoded string to decode.

Returns
-------

string
   Decoded string.

Example
-------

.. code-block:: bulang

   import base64;
   
   var decoded = base64.decode("SGVsbG8gV29ybGQ=");
   print(decoded);  // "Hello World"
