Runtime and Processes
=====================

This chapter covers BuLang runtime flow that does not fit cleanly under basic syntax:
processes, frame scheduling, imports, includes, and low-level control flow.

Processes
---------

Processes are BuLang's concurrency primitive.

.. code-block:: bulang

   process Enemy(startX, startY) {
       x = startX;
       y = startY;

       loop {
           x += velx;
           y += vely;
           frame;
       }
   }

   Enemy(100, 200);
   Enemy(200, 300);

Frame and Exit
--------------

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Keyword / Function
     - Description
   * - ``frame;``
     - Yield for one full frame (equivalent to ``frame(100);``)
   * - ``frame(percent);``
     - Yield for a percentage of a frame
   * - ``exit;``
     - Terminate current process with exit code 0
   * - ``exit(code);``
     - Terminate current process with a specific exit code
   * - ``ticks(dt)``
     - Advance process scheduler / VM update by delta

Process Helpers
---------------

.. list-table::
   :widths: 25 75
   :header-rows: 1

   * - Helper
     - Description
   * - ``type ProcessName``
     - Resolve a process type / blueprint
   * - ``proc(id)``
     - Get process reference from integer id
   * - ``get_id(ref)``
     - Get process id from process reference

Module Loading
--------------

.. code-block:: bulang

   import math;
   using math;
   include "utils.bu";
   require "my_plugin";

.. list-table::
   :widths: 20 80
   :header-rows: 1

   * - Statement
     - Description
   * - ``import module;``
     - Load a module namespace
   * - ``using module;``
     - Flatten imported module names into current scope
   * - ``include "file.bu";``
     - Inline another source file during compilation
   * - ``require "plugin";``
     - Load runtime plugin(s)

Labels, Goto, and Gosub
-----------------------

.. code-block:: bulang

   myLabel:
       print("at label");

   goto myLabel;

   gosub myRoutine;
   print("returned");

   myRoutine:
       print("inside subroutine");
       return;

Notes
-----

- Processes are the supported public concurrency model.
- ``fiber`` is not a public language keyword in the current syntax.
- ``switch`` cases auto-exit; use loops plus ``break`` / ``continue`` for iterative flow.
