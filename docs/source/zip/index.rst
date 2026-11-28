Zip Module
==========

.. code-block:: bulang

   import zip;

ZIP archive operations: inspect, read, extract, and create archives.

Functions
---------

.. list-table::
   :widths: 20 20 60
   :header-rows: 1

   * - Function
     - Returns
     - Description
   * - ``zip.list(path)``
     - ``array``
     - List archive entries
   * - ``zip.read(path, entry)``
     - ``string``
     - Read entry as UTF-8 text
   * - ``zip.read_buffer(path, entry)``
     - ``buffer``
     - Read entry as binary buffer
   * - ``zip.extract(path, destDir)``
     - ``bool``
     - Extract full archive
   * - ``zip.create(path, files)``
     - ``bool``
     - Create archive from array of file maps

List Entry Shape
----------------

.. code-block:: bulang

   [
       {
           name: "README.md",
           size: 1200,
           compressed: 490
       }
   ]

Examples
--------

.. code-block:: bulang

   import zip;

   var entries = zip.list("archive.zip");
   var readme = zip.read("archive.zip", "README.md");

   if (zip.extract("archive.zip", "./output/")) {
       print("Extracted successfully");
   }

Notes
-----

- ``read()`` assumes text content.
- ``read_buffer()`` is the safe choice for binary data.
- ``create()`` supports nested paths like ``dir/file.txt``.
