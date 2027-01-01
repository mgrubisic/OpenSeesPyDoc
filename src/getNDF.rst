.. include:: sub.txt

==============
getNDF command
==============

.. function:: getNDF(<nodeTag>)

   Return the number of degrees of freedom per node of the current model (or of a specific node if ``nodeTag`` is supplied), returned as a one-element list ``[ndf]`` in OpenSeesPy.

   ========================   =============================================================
   ``nodeTag`` |int|          optional tag of a specific node
   ========================   =============================================================

.. seealso::

   :doc:`getNDM`, :doc:`model`, :doc:`nodeDOFs`
