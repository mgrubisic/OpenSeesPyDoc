.. include:: sub.txt

===========================
getEleLoadClassTags command
===========================

.. function:: getEleLoadClassTags(<patternTag>)

   Return a list of internal integer class tags of elemental loads in the domain, optionally filtered by a specific load pattern tag.

   ========================   =============================================================
   ``patternTag`` |int|       optional load pattern tag; if omitted, returns class tags across all load patterns
   ========================   =============================================================

.. seealso::

   :doc:`getEleLoadTags`, :doc:`getEleLoadData`, :doc:`eleload`
