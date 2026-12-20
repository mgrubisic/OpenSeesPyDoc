.. include:: sub.txt

====================
ElasticFrame Section
====================

This command constructs a 3D linear-elastic ``FrameSection`` (``ElasticLinearFrameSection3d``, ported from Xara) for use with the new generation 3D frame element family (:doc:`ExactFrame3d`, :doc:`ShearFrame3d`, :doc:`PrismFrame3d`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`). It natively supports axial, biaxial bending (including product of inertia :math:`I_{yz}`), Saint-Venant torsion, Timoshenko shear areas :math:`A_y, A_z`, Vlasov warping :math:`C_w`, centroid offsets, and per-unit-length mass.

.. function:: section('ElasticFrame', secTag, E, A, Iz, Iy, G, J, <'-Ay', Ay>, <'-Az', Az>, <'-alphaY', alphaY>, <'-alphaZ', alphaZ>, <'-Iyz', Iyz>, <'-Cw', Cw>, <'-Qy', Qy>, <'-Qz', Qz>, <'-mass', rho>)
   :noindex:

   ===================================   ===========================================================================
   ``secTag`` |int|                      unique section object tag
   ``E`` |float|                         Young's modulus
   ``A`` |float|                         cross-sectional area
   ``Iz`` |float|                        second moment of area about local z-axis (:math:`\int y^2 \, dA`)
   ``Iy`` |float|                        second moment of area about local y-axis (:math:`\int z^2 \, dA`)
   ``G`` |float|                         shear modulus
   ``J`` |float|                         torsional constant
   ``'-Ay', Ay`` / ``'-alphaY', aY``     optional effective shear area along local y (or shear factor :math:`A_y = \alpha_y A`)
   ``'-Az', Az`` / ``'-alphaZ', aZ``     optional effective shear area along local z (or shear factor :math:`A_z = \alpha_z A`)
   ``'-Iyz', Iyz`` |float|               optional product of inertia (:math:`\int yz \, dA`, default ``0.0``)
   ``'-Cw', Cw`` |float|                 optional warping constant (default ``0.0``)
   ``'-Qy', Qy`` / ``'-Qz', Qz``         optional first moments of area (default ``0.0``)
   ``'-mass', rho`` |float|              optional mass per unit length (default ``0.0``)
   ===================================   ===========================================================================

.. note::

   #. All new 3D frame elements also accept classic OpenSees sections (such as :doc:`elasticSection` and :doc:`fibersection`) automatically via ``FrameSectionAdapter``, while ``ElasticFrame`` provides direct 12-component coupled stiffness and full shear/warping support without adapter overhead.
   #. Implements DDM sensitivity (``setParameter`` / ``getStressResultantSensitivity``) and ``sendSelf`` / ``recvSelf``.

.. seealso::

   :doc:`FrameFiber`, :doc:`elasticSection`, :doc:`PrismFrame3d`, :doc:`ForceFrame3d`, :doc:`ExactFrame3d`
