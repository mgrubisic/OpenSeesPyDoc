.. include:: sub.txt

==================
initialize command
==================

.. function:: initialize()

   Force initialization of the current analysis object (constructing equation numbering, constraint mappings, and linear system storage) without advancing an analysis step. Useful before querying :doc:`systemSize`, :doc:`printA`, or :doc:`nodeDOFs`.

.. seealso::

   :doc:`analysis`, :doc:`analyze`, :doc:`systemSize`
