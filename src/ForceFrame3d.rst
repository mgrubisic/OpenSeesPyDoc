.. include:: sub.txt

=====================
ForceFrame3d Element
=====================

This command constructs a two-node force-based (flexibility) 3D nonlinear frame element (ported from Xara) with templated stack-allocated integration loops, optional Timoshenko shear flexibility, automatic step-subdivision state determination for tough nonlinearities, DDM response sensitivity, and pluggable 3D frame geometric transformations.

.. function:: element('ForceFrame3d', eleTag, iNode, jNode, transfTag, integTag, <'-iter', maxIter, tol>, <'-mass', rho>, <'-cMass'>, <'-shear', flag>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``iNode``, ``jNode`` |int|            end node tags
   ``transfTag`` |int|                   tag of a previously defined 3D geometric transformation (``Linear``, ``PDelta``, ``Corotational``, or ``CorotationalBattini``)
   ``integTag`` |int|                    tag of a previously defined :doc:`beamIntegration` rule (2 to 10 integration points; sections may be :doc:`ElasticFrame`, :doc:`FrameFiber`, or classic OpenSees 3D sections)
   ``'-iter', maxIter, tol``             optional maximum internal state-determination iterations (default ``10``) and energy tolerance (default ``1e-12``)
   ``'-mass', rho`` |float|              optional mass per unit length
   ``'-cMass'``                          optional flag to use consistent mass matrix
   ``'-shear', flag`` |int|              ``0`` (default) Euler-Bernoulli 4-component section resultant (:math:`N, T, M_y, M_z`); ``1`` Timoshenko 6-component resultant including :math:`V_y, V_z`
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``ForceFrame``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Valid ``eleResponse`` queries include ``'forces'``, ``'localForce'``, ``'basicForce'``, ``'basicDeformation'``, ``'plasticDeformation'``, ``'basicStiffness'``, ``'integrationPoints'``, ``'integrationWeights'``, ``'section', ip, ...``, and ``'energy'``.

.. seealso::

   :doc:`ForceBeamColumn`, :doc:`MixedFrame3d`, :doc:`PrismFrame3d`, :doc:`ExactFrame3d`, :doc:`ElasticFrame`, :doc:`FrameFiber`
