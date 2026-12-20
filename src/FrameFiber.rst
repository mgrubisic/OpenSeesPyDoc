.. include:: sub.txt

==================
FrameFiber Section
==================

This command constructs a 3D fiber-discretized ``FrameSection`` (``FrameFiberSection3d``, ported from Xara) for nonlinear 3D frame elements (:doc:`ExactFrame3d`, :doc:`ShearFrame3d`, :doc:`PrismFrame3d`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`). Axial force and biaxial bending moments are integrated over uniaxial fibers while linear-elastic torsion and shear stiffnesses are supplied directly.

.. function:: section('FrameFiber', secTag, <'-GJ', GJ>, <'-GAy', GAy>, <'-GAz', GAz>, <'-G', G>, <'-J', J>, <'-Ay', Ay>, <'-Az', Az>, <'-mass', rho>, '-fiber', y1, z1, A1, matTag1, ...)
   :noindex:

   =======================================   =======================================================================
   ``secTag`` |int|                          unique section object tag
   ``'-GJ', GJ`` |float|                     torsional stiffness :math:`GJ`
   ``'-GAy', GAy`` / ``'-GAz', GAz``         optional transverse shear stiffnesses :math:`GA_y`, :math:`GA_z`
   ``'-G', G`` / ``'-J', J``                 optional shear modulus and torsional constant (alternative to ``-GJ``)
   ``'-Ay', Ay`` / ``'-Az', Az``             optional effective shear areas (used with ``-G``)
   ``'-mass', rho`` |float|                  optional mass per unit length
   ``'-fiber', y, z, A, matTag``             repeat for each uniaxial fiber: local coordinates ``y, z``, area ``A``, and ``UniaxialMaterial`` tag ``matTag``
   =======================================   =======================================================================

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.uniaxialMaterial('Steel02', 1, 400.0, 200000.0, 0.01)
   ops.section(
       'FrameFiber', 1,
       '-GJ', 80000.0 * 0.008,
       '-GAy', 80000.0 * 0.16,
       '-GAz', 80000.0 * 0.16,
       '-fiber', -0.2, -0.1, 0.05, 1,
       '-fiber',  0.2, -0.1, 0.05, 1,
       '-fiber', -0.2,  0.1, 0.05, 1,
       '-fiber',  0.2,  0.1, 0.05, 1,
   )

.. note::

   #. Supports fiber response queries (``'fiberData'``, ``'fiberData2'``, ``'energy'``, ``'numFailedFiber'``), DDM sensitivity, and ``sendSelf`` / ``recvSelf``.

.. seealso::

   :doc:`ElasticFrame`, :doc:`fibersection`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`, :doc:`ExactFrame3d`
