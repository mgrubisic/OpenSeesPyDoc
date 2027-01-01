.. include:: sub.txt

==============
printX command
==============

.. function:: printX(<'-file', filename>, <'-ret'>, <'-precision', nSD>)

   Print or return the current solution increment vector :math:`\mathbf{x} = \mathbf{A}^{-1}\mathbf{b}` stored in the linear system of equations (analogous to :doc:`printA` and :doc:`printB`).

   ===============================   =============================================================
   ``'-file', filename`` |str|       optional output file path to write the vector
   ``'-ret'`` |str|                  optional flag to return the vector as a Python list of floats
   ``'-precision', nSD`` |int|       optional number of significant digits for text output
   ===============================   =============================================================

.. note::

   Added in OpenSees PR `#1209 <https://github.com/OpenSees/OpenSees/pull/1209>`__.

.. seealso::

   :doc:`printA`, :doc:`printB`, :doc:`systemSize`
