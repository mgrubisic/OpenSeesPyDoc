.. include:: sub.txt

======================
getEleLoadData command
======================

.. function:: getEleLoadData(<patternTag>)

   Return a flat list of floating-point load data values for elemental loads in the domain, optionally filtered by a specific load pattern tag.

   ========================   =============================================================
   ``patternTag`` |int|       optional load pattern tag; if omitted, returns elemental load data across all load patterns
   ========================   =============================================================

.. seealso::

   :doc:`getEleLoadTags`, :doc:`getEleLoadClassTags`, :doc:`eleload`
