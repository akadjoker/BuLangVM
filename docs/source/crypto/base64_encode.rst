base64.encode
=============

Encode a string to Base64 format.

Syntax
------

.. code-block:: bulang

   base64.encode(data)

Parameters
----------

``data`` : string
   The string to encode.

Returns
-------

string
   Base64 encoded string.

Example
-------

.. code-block:: bulang

   import base64;
   
   var encoded = base64.encode("Hello World");
   print(encoded);  // "SGVsbG8gV29ybGQ="
   
   // Encode binary-like data
   var token = base64.encode("user:password");
   print(token);  // "dXNlcjpwYXNzd29yZA=="
