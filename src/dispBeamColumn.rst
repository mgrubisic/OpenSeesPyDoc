.. include:: sub.txt

=================
 dispBeamColumn
=================

.. function:: element('dispBeamColumn',eleTag,*eleNodes,transfTag,integrationTag,<'-cMass'>,<'-mass',mass>,<'-damp',dampTag>)
   :noindex:

   Create a dispBeamColumn element.

   ==========================   =============================================================
   ``eleTag`` |int|             tag of the element
   ``eleNodes`` |listi|         list of two node tags
   ``transfTag`` |int|          tag of transformation
   ``integrationTag`` |int|     tag of :func:`beamIntegration`
   ``'-cMass'`` |str|           to form consistent mass matrix (optional, default = lumped mass matrix)
   ``'-mass', mass`` |float|    element mass density (per unit length), from which a lumped-mass matrix is formed (optional; default ``0.0``)
   ``'-damp', dampTag`` |int|   tag of a previously defined elemental :doc:`damping` object (optional)
   ==========================   =============================================================

