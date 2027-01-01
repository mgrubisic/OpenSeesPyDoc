.. include:: sub.txt

=======================
getNodeLoadData command
=======================

.. function:: getNodeLoadData(<patternTag>)

   Return a flat list of floating-point nodal load components in the domain, optionally filtered by a specific load pattern tag.

   ========================   =============================================================
   ``patternTag`` |int|       optional load pattern tag; if omitted, returns nodal load data across all load patterns
   ========================   =============================================================

.. seealso::

   :doc:`getNodeLoadTags`, :doc:`load`, :doc:`getPatterns`
