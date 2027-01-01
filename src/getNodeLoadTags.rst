.. include:: sub.txt

=======================
getNodeLoadTags command
=======================

.. function:: getNodeLoadTags(<patternTag>)

   Return a list of node tags that have nodal loads (created via :doc:`load`), optionally filtered by a specific load pattern tag.

   ========================   =============================================================
   ``patternTag`` |int|       optional load pattern tag; if omitted, returns node tags across all load patterns
   ========================   =============================================================

.. seealso::

   :doc:`getNodeLoadData`, :doc:`load`, :doc:`getPatterns`
