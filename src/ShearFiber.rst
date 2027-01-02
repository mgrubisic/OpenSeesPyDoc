.. include:: sub.txt

=========================================
MultiaxialFiber (ShearFiber) Section
=========================================

.. _ShearFiber:

.. important::

   **OpenSees-GRIT extension (after v3.8.7.1) & Xara.** ``MultiaxialFiber`` (also registered under the alias ``ShearFiber``) is available in both the Python and Tcl interpreters on the OpenSees-GRIT development ``master`` branch (ported from Xara); it is not yet included in released public wheels.

A ``MultiaxialFiber`` (``ShearFiber``) section discretizes a 3D frame cross-section into fibers with coupled axial-bending-shear-torsion-warping response using 3D or beam-fiber multiaxial ``nDMaterial`` laws (such as :doc:`J2BeamThread3d` or :doc:`BeamFiber`) and optional warping modes.

.. function:: section('MultiaxialFiber', secTag, <'-mixed', mode>, <'-wagner'>, <'-mass', mass>, <'-fiber', y, z, area, matTag, <'-warp', w0, w0y, w0z>>, ...)
   :noindex:

   ========================================   ==========================================================================
   ``secTag`` |int|                           unique section tag
   ``'-mixed', mode`` |str|                   optional mixed/warping formulation (aliases ``'-warpType'``, ``'-formulation'``):
                                              ``'None'`` (default), ``'UT'``, ``'U02'``, ``'Equilibrium'`` (``'NR'``),
                                              ``'Energetic'`` (``'UE'``), or ``'Constant'`` (``'UG'``)
   ``'-wagner'`` |str|                        optional flag enabling Wagner nonlinear torsion-axial coupling
   ``'-mass', mass`` |float|                  optional section mass per unit length (alias ``'-rho'``)
   ``'-fiber', y, z, area, matTag``           optional inline fiber definition using an ``nDMaterial`` tag (repeatable)
   ``'-warp', w0, w0y, w0z``                  optional warping mode ``[w0, dw/dy, dw/dz]`` attached to the preceding ``'-fiber'``
   ========================================   ==========================================================================

Fibers can be added either **inline** via repeatable ``'-fiber'`` flags or via standard :doc:`fiber`, :doc:`patch`, and :doc:`layer` commands immediately following ``ops.section('MultiaxialFiber', secTag)`` (or ``ops.section('ShearFiber', secTag)``).

OpenSees-GRIT Python Example
----------------------------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)
   ops.node(1, 0.0, 0.0, 0.0)
   ops.node(2, 2.0, 0.0, 0.0)
   ops.fix(1, 1, 1, 1, 1, 1, 1)

   # Multiaxial beam-fiber material (J2BeamThread3d or BeamFiber)
   ops.nDMaterial('J2BeamThread3d', 1, 200.0e9, 0.3, 250.0e6, 1.0e9, 1.0e9)

   # Define section and fibers (also supports ops.patch and ops.layer)
   ops.section('MultiaxialFiber', 1)
   ops.fiber( 0.05,  0.05, 0.0025, 1)
   ops.fiber(-0.05,  0.05, 0.0025, 1)
   ops.fiber(-0.05, -0.05, 0.0025, 1)
   ops.fiber( 0.05, -0.05, 0.0025, 1)

   ops.geomTransf('Linear', 1, 0.0, 0.0, 1.0)
   ops.beamIntegration('Lobatto', 1, 1, 3)
   ops.element('ForceFrame3d', 1, 1, 2, 1, 1)  # also compatible with forceBeamColumn & dispBeamColumn

Tcl Syntax
----------

.. code-block:: tcl

   section MultiaxialFiber $secTag -fiber $y $z $area $matTag ...

.. note::

   #. Also registered under the alias ``'ShearFiber'`` in both Python and Tcl.
   #. Compatible with new-generation Xara frame elements (:doc:`ForceFrame3d`, :doc:`ExactFrame3d`, :doc:`MixedFrame3d`, :doc:`ShearFrame3d`) as well as classic :doc:`ForceBeamColumn` and :doc:`dispBeamColumn` (active stiffness subblock inversion in ``getSectionFlexibility()``).
   #. Each fiber accepts optional warping modes (up to three modes, each specified as ``[amplitude, dw/dy, dw/dz]``).
   #. Supports ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``SEC_TAG_MultiaxialFiberSection``).
   #. Valid :doc:`eleResponse` queries: ``'force'`` and ``'deformation'``; valid :doc:`setParameter` target: ``'warp', fiber, field``.

References
----------

* Perez, C. M. (2026). "Nonlinear Modeling of Frame Members for Rapid Infrastructure Assessment." Ph.D. Dissertation, University of California, Berkeley.

.. seealso::

   :doc:`J2BeamThread3d`, :doc:`ForceFrame3d`, :doc:`ndfiber`, :doc:`FrameFiber`, :doc:`fibersection`, :doc:`MCFTBeamFiber2d`
