.. include:: sub.txt

=====================
ExactFrame3d Element
=====================

This command constructs a geometrically exact 3D Simo-Vu-Quoc Cosserat rod / beam element (ported from Xara). It supports arbitrarily large 3D translations, finite spatial rotations on :math:`SO(3)`, and shear deformation using 2, 3, or 4 nodes with reduced Gauss-Legendre integration (:math:`n_{\text{en}} - 1` integration points) to avoid shear locking.

.. function:: element('ExactFrame3d', eleTag, n1, n2, <n3, <n4>>, transfTag, secTag)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``n1``, ``n2`` |int|                  end node tags (optional interior nodes ``n3`` for 3-node quadratic or ``n3, n4`` for 4-node cubic interpolation)
   ``transfTag`` |int|                   tag of a previously defined 3D geometric transformation (provides initial reference triad orientation)
   ``secTag`` |int|                      tag of a previously defined 3D section (:doc:`ElasticFrame`, :doc:`FrameFiber`, or any classic OpenSees 3D section via ``FrameSectionAdapter``)
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``ExactFrame``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Because ``ExactFrame3d`` resolves finite 3D kinematics directly on :math:`SO(3)`, a single 3-node or 4-node mesh accurately captures large-rotation benchmarks such as complete :math:`360^\circ` cantilever roll-up under pure end moment (:math:`M = 2\pi EI / L`).
   #. Valid ``eleResponse`` queries: ``'forces'`` / ``'globalForce'``, ``'localForce'``, ``'stiffness'``, ``'integrationPoints'``, ``'integrationWeights'``, and ``'section', ip, ...``.

Example
-------

.. code-block:: python

   import math
   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)
   L, nele = 10.0, 8
   for i in range(2 * nele + 1):
       ops.node(i + 1, L * i / (2 * nele), 0.0, 0.0)
   ops.fix(1, 1, 1, 1, 1, 1, 1)
   ops.geomTransf('Linear', 1, 0.0, 0.0, 1.0)
   ops.section('ElasticFrame', 1, 1e4, 1.0, 1.0, 1.0, 5e3, 1.0, '-Ay', 1.0, '-Az', 1.0)
   for e in range(nele):
       n1 = 2 * e + 1
       ops.element('ExactFrame3d', e + 1, n1, n1 + 1, n1 + 2, 1, 1)

.. seealso::

   :doc:`ShearFrame3d`, :doc:`PrismFrame3d`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`, :doc:`ElasticFrame`, :doc:`FrameFiber`
