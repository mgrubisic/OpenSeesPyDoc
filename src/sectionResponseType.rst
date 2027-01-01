.. include:: sub.txt

===========================
sectionResponseType command
===========================

.. function:: sectionResponseType(eleTag, secNum)

   Return the list of section response code strings (for example, ``['P', 'MZ']`` in 2D or ``['P', 'MZ', 'MY', 'T']`` in 3D) for integration section ``secNum`` (1-based) of element ``eleTag``.

   ========================   =============================================================
   ``eleTag`` |int|           tag of the beam-column or shell element
   ``secNum`` |int|           1-based section / integration-point index along the element
   ========================   =============================================================

.. note::

   Added in OpenSees PR `#1680 <https://github.com/OpenSees/OpenSees/pull/1680>`__.

.. seealso::

   :doc:`sectionForce`, :doc:`sectionDeformation`, :doc:`sectionTag`
