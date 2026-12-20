.. include:: sub.txt

=====================
MixedFrame3d Element
=====================

This command constructs a two-node mixed force-displacement 3D nonlinear beam-column element (ported from Xara, based on Denavit and Hajjar's mixed formulation) that interpolates both internal forces and section deformations along the element length.

.. function:: element('MixedFrame3d', eleTag, iNode, jNode, transfTag, integTag, <'-mass', rho>, <'-doRayleigh', flag>, <'-geom', flag>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``iNode``, ``jNode`` |int|            end node tags
   ``transfTag`` |int|                   tag of a previously defined 3D ``geomTransf`` (``Linear``, ``PDelta``, ``Corotational``, or ``CorotationalBattini``)
   ``integTag`` |int|                    tag of a previously defined :doc:`beamIntegration` rule (1 to 10 integration points; sections may be :doc:`ElasticFrame`, :doc:`FrameFiber`, or classic OpenSees 3D sections)
   ``'-mass', rho`` |float|              optional mass per unit length (default ``0.0``)
   ``'-doRayleigh', flag`` |int|         optional flag to include Rayleigh damping (default ``0``)
   ``'-geom', flag`` |int|               ``1`` (default) include internal geometric nonlinearity; ``0`` (or ``'-geomLinear'``) linear internal kinematics
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``MixedFrame``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Registered in ``FEM_ObjectBrokerAllClasses`` (``ELE_TAG_MixedFrame3d``).

.. seealso::

   :doc:`ForceFrame3d`, :doc:`PrismFrame3d`, :doc:`ExactFrame3d`, :doc:`ElasticFrame`, :doc:`FrameFiber`
