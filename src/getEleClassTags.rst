.. include:: sub.txt

=======================
getEleClassTags command
=======================

.. function:: getEleClassTags(<eleTag>)

   Return the internal integer class tag(s) of elements in the domain.

   ========================   =============================================================
   ``eleTag`` |int|           optional tag of a specific element; if omitted, returns a list of class tags for all elements in the domain
   ========================   =============================================================

.. seealso::

   :doc:`getEleTags`, :doc:`getNumElements`, :doc:`eleType`
