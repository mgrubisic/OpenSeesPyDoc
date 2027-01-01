.. include:: sub.txt

=======================
setMaxOpenFiles command
=======================

.. function:: setMaxOpenFiles(maxFiles)

   Increase the maximum number of simultaneously open files allowed by the C runtime (useful on Windows when defining a large number of file-based :doc:`recorder` objects).

   ========================   =============================================================
   ``maxFiles`` |int|         maximum number of simultaneously open file descriptors
   ========================   =============================================================

.. seealso::

   :doc:`recorder`, :doc:`nodeRecorder`, :doc:`elementRecorder`
