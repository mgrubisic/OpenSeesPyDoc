.. include:: sub.txt

==============
getNDM command
==============

.. function:: getNDM(<nodeTag>)

   Return the number of spatial dimensions of the current model (or of a specific node if ``nodeTag`` is supplied), returned as a one-element list ``[ndm]`` in OpenSeesPy.

   ========================   =============================================================
   ``nodeTag`` |int|          optional tag of a specific node
   ========================   =============================================================

.. seealso::

   :doc:`getNDF`, :doc:`model`, :doc:`nodeDOFs`
