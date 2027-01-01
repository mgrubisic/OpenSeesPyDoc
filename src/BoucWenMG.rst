.. include:: sub.txt

===================
BoucWenMG Material
===================

This command constructs an extended degrading and pinching Bouc-Wen uniaxial hysteretic material (ported from Xara) with normalized stiffness/strength degradation, Gaussian pinching slip evolution, and reloading pivot regimes suitable for nonlinear joints, shear walls, and structural dampers.

.. function:: uniaxialMaterial('BoucWenMG', matTag, eta, k0, sy0, sig, lam, mup, sigp, rsmax, n, alpha, alpha1, alpha2, betam1)
   :noindex:

   =============================   ===========================================================================
   ``matTag`` |int|                unique uniaxial material tag
   ``eta`` |float|                 hysteretic shape parameter :math:`\eta_1` (:math:`\eta_2 = 1 - \eta_1`)
   ``k0`` |float|                  initial elastic stiffness
   ``sy0`` |float|                 initial yield stress / force
   ``sig`` |float|                 Gaussian pinching width parameter :math:`\sigma`
   ``lam`` |float|                 pinching center stress ratio :math:`\lambda`
   ``mup`` |float|                 mean ductility / strain ratio for pinching activation :math:`\mu_p`
   ``sigp`` |float|                standard deviation for pinching activation :math:`\sigma_p`
   ``rsmax`` |float|               maximum pinching slip factor :math:`r_{s,\max}`
   ``n`` |float|                   Bouc-Wen transition sharpness exponent
   ``alpha`` |float|               post-yield elastic stiffness ratio
   ``alpha1`` |float|              stiffness degradation pivot parameter :math:`\alpha_1`
   ``alpha2`` |float|              stiffness degradation recovery weighting :math:`\alpha_2`
   ``betam1`` |float|              energy-based strength degradation parameter :math:`\beta_{m1}`
   =============================   ===========================================================================

.. note::

   #. All 13 constitutive parameters may also be passed via keyword flags (``'-eta'``, ``'-k0'``, ``'-sy0'``, ``'-sig'``, ``'-lam'``, ``'-mup'``, ``'-sigp'``, ``'-rsmax'``, ``'-n'``, ``'-alpha'``, ``'-alpha1'``, ``'-alpha2'``, ``'-betam1'``).
   #. In `Xara <https://xara.dev/>`_, this degrading/pinching Bouc-Wen formulation is also documented under the name ``DegradingPinchedBW`` (Pelliciari, Lavorato et al.).
   #. Supports full ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``MAT_TAG_BoucWenMG``).

.. seealso::

   :doc:`BoucWen`, :doc:`BWBN`, :doc:`UniaxialDamage`
