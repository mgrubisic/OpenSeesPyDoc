.. include:: sub.txt

======================
getEleLoadTags command
======================

.. function:: getEleLoadTags(<patternTag>)

   Return a list of element tags associated with elemental loads (created via :doc:`eleload`), optionally filtered by a specific load pattern tag.

   ========================   =============================================================
   ``patternTag`` |int|       optional load pattern tag; if omitted, returns element load tags across all load patterns
   ========================   =============================================================

.. seealso::

   :doc:`getEleLoadClassTags`, :doc:`getEleLoadData`, :doc:`eleload`
