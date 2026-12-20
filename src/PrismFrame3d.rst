.. include:: sub.txt

=====================
PrismFrame3d Element
=====================

This command constructs a two-node prismatic 3D elastic frame element (ported from Xara) supporting optional Timoshenko shear deformations, end-moment hinge releases about local y and z axes, consistent or lumped mass matrices, DDM response sensitivity, and pluggable 3D frame geometric transformations.

.. function:: element('PrismFrame3d', eleTag, iNode, jNode, transfTag, secTag, <'-mass', rho>, <'-cMass'>, <'-releasez', r>, <'-releasey', r>, <'-shear', flag>, <'-geom', flag>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``iNode``, ``jNode`` |int|            end node tags
   ``transfTag`` |int|                   tag of a previously defined 3D geometric transformation (``Linear``, ``PDelta``, ``Corotational``, or ``CorotationalBattini``)
   ``secTag`` |int|                      tag of a previously defined 3D section (:doc:`ElasticFrame`, :doc:`FrameFiber`, or classic OpenSees 3D section)
   ``'-mass', rho`` |float|              optional mass per unit length (overrides section density if provided)
   ``'-cMass'``                          optional flag to use consistent mass matrix instead of lumped mass
   ``'-releasez', r`` |int|              moment release about local z-axis: ``0`` none, ``1`` node I, ``2`` node J, ``3`` both ends
   ``'-releasey', r`` |int|              moment release about local y-axis: ``0`` none, ``1`` node I, ``2`` node J, ``3`` both ends
   ``'-shear', flag`` |int|              ``1`` (default) include Timoshenko shear deformation if section supplies shear areas; ``0`` Euler-Bernoulli
   ``'-geom', flag`` |int|               optional internal geometric stiffness flag (default ``0``)
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``PrismFrame``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Valid ``eleResponse`` queries include ``'forces'`` / ``'globalForce'``, ``'localForce'``, ``'basicForce'``, ``'basicDeformation'``, and ``'basicStiffness'``.

.. seealso::

   :doc:`elasticBeamColumn`, :doc:`ElasticTimoshenkoBeam`, :doc:`ForceFrame3d`, :doc:`ExactFrame3d`, :doc:`ElasticFrame`
