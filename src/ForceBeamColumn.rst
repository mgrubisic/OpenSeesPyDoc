.. include:: sub.txt

=================
 forceBeamColumn
=================

.. function:: element('forceBeamColumn',eleTag,*eleNodes,transfTag,integrationTag,<'-iter',maxIter,tol>,<'-subdivide',numSub,subFac>,<'-mass',mass>,<'-damp',dampTag>)
   :noindex:

   Create a ForceBeamColumn element.

   =================================================   =============================================================
   ``eleTag`` |int|                                    tag of the element
   ``eleNodes`` |listi|                                a list of two element nodes
   ``transfTag`` |int|                                 tag of transformation
   ``integrationTag`` |int|                            tag of :func:`beamIntegration`
   ``'-iter', maxIter, tol`` |int|, |float|            maximum number of iterations and tolerance to satisfy element compatibility (optional; defaults ``maxIter=10``, ``tol=1e-12``)
   ``'-subdivide', numSub, subFac`` |int|, |float|     optional maximum number of load-step subdivisions (default ``4``) and subdivision factor (default ``10.0``) used during element state determination
   ``'-mass', mass`` |float|                           element mass density (per unit length), from which a lumped-mass matrix is formed (optional; default ``0.0``)
   ``'-damp', dampTag`` |int|                          tag of a previously defined elemental :doc:`damping` object (optional)
   =================================================   =============================================================

