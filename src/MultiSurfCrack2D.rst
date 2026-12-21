.. include:: sub.txt

===========================
MultiSurfCrack2D nDMaterial
===========================

This command constructs a 2D multi-surface plasticity interface material (``MultiSurfCrack2D``, ported from Xara / RESSLab) for modeling the cyclic shear-normal response of reinforced concrete cracks, including crack-width-dependent MCFT aggregate interlock, frictional unloading/pinching, tension cutoff, and compression crushing. It is intended for use with 2D :doc:`zeroLengthND` interface elements.

.. function:: nDMaterial('MultiSurfCrack2D', matTag, E, H, M, K, Eunl, Hunl, Munl, Kunl, fc, ag, fcl, Acr, rho_lok, chi_lok, rho_act, mu, chi_act, zeta, kappa, theta, w, <cPath>)
   :noindex:

   ========================================   ===========================================================================
   ``matTag`` |int|                           unique nDMaterial tag
   ``E, H, M, K`` |float|                     2x2 initial elastic loading stiffness matrix entries (stress/length)
   ``Eunl, Hunl, Munl, Kunl`` |float|         2x2 initial elastic unloading stiffness matrix entries (stress/length)
   ``fc`` |float|                             concrete compressive strength (MPa)
   ``ag`` |float|                             maximum aggregate diameter (mm)
   ``fcl`` |float|                            crack closure stress magnitude (MPa)
   ``Acr`` |float|                            nominal crack area (thickness times discretization length)
   ``rho_lok`` |float|                        aggregate interlock dilation parameter
   ``chi_lok`` |float|                        cohesion ratio for the interlock yield surface
   ``rho_act`` |float|                        rubble / unloading dilation parameter
   ``mu`` |float|                             unloading friction coefficient
   ``chi_act`` |float|                        unloading activation cohesion ratio
   ``zeta`` |float|                           slip break point (pinching parameter)
   ``kappa`` |float|                          roughness transition parameter
   ``theta`` |float|                          average contact angle (radians)
   ``w`` |float|                              initial residual crack width (mm)
   ``cPath`` |int|                            optional load-path flag: ``1`` for constant-width path, ``0`` otherwise (default ``0``)
   ========================================   ===========================================================================

.. note::

   #. Order is ``2`` (normal opening and tangential shear slip); use with :doc:`zeroLengthND` in 2D models (``ndm=2, ndf=2``).
   #. Supports ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``ND_TAG_MultiSurfCrack2D``).

.. seealso::

   :doc:`zeroLengthND`, :doc:`FariaPlasticDamage`, :doc:`ASDConcrete3D`
