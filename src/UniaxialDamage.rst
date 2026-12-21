.. include:: sub.txt

========================
UniaxialDamage Material
========================

This command constructs a FEDEASLab cyclic damage and fracture wrapper (``DegradingUniaxialWrapper``, ported from Xara) that adds energy-based strength and stiffness degradation, asymmetric positive/negative damage evolution, and optional fracture to any existing ``uniaxialMaterial``.

.. function:: uniaxialMaterial('UniaxialDamage', matTag, wrapTag, '-iso'|'-pos'|'-neg', evolType, *evolParams, <'-Cd0', Cd0>, <'-Cd1', Cd1>, <'-Psi_d0', psi0>, <'-Psi_d1', psi1>, <'-Ccd', Ccd>, <'-Cwc', Cwc>, <'-E', E>, <'-fy', fy>, <'-frac', psiF, psiU>, <'-tol', tol>)
   :noindex:

   ========================================   ===========================================================================
   ``matTag`` |int|                           unique uniaxial material tag
   ``wrapTag`` |int|                          tag of the previously defined base ``uniaxialMaterial`` to wrap
   ``'-iso' | '-pos' | '-neg'`` |str|         damage direction: isotropic (symmetric ``pos``/``neg``), positive only, or negative only
   ``evolType`` |str|                         damage evolution law: ``'none'``, ``'bilinear'``, ``'trilinear'``, ``'mbeta'``, ``'obeta'``, ``'weibull'``, or ``'lognormal'``
   ``evolParams`` |listf|                     shape parameters for ``evolType`` (2 params for ``mbeta``/``obeta``/``weibull``/``lognormal``; 2 or 3 for ``bilinear``; 4 or 5 for ``trilinear``)
   ``'-Psi_d0', psi0`` |float|                energy dissipation threshold for damage initiation (default ``0.0``)
   ``'-Psi_d1', psi1`` |float|                energy dissipation threshold for full damage (default ``0.0``)
   ``'-Cd0', Cd0`` |float|                    normalized initiation factor (used with ``-E`` and ``-fy`` when ``Psi_d0`` and ``Psi_d1`` are omitted)
   ``'-Cd1', Cd1`` |float|                    normalized ultimate factor (used with ``-E`` and ``-fy``)
   ``'-E', E`` |float|                        reference elastic modulus for yield-energy scaling :math:`\psi_y = f_y^2 / (2E)`
   ``'-fy', fy`` |float|                      reference yield stress for yield-energy scaling
   ``'-Ccd', Ccd`` |float|                    coupling coefficient between positive and negative energy dissipation (default ``1.0``)
   ``'-Cwc', Cwc`` |float|                    cyclic reloading weighting factor inside previous peak excursions (default ``0.0``)
   ``'-frac', psiF, psiU`` |float|            optional fracture transition thresholds (used with ``'mbeta'``)
   ``'-tol', tol`` |float|                    residual stiffness/strength floor :math:`d_{\max} = 1 - \text{tol}` (default ``1e-10``)
   ========================================   ===========================================================================

.. code-block:: python

   ops.uniaxialMaterial('ElasticPP', 1, 20000.0, 0.02)
   ops.uniaxialMaterial(
       'UniaxialDamage', 2, 1,
       '-iso', 'bilinear', 0.5, 0.5, 0.85,
       '-Psi_d0', 4.0, '-Psi_d1', 40.0, '-Ccd', 1.0, '-Cwc', 0.5,
   )

.. note::

   #. Also available under the aliases ``FedeasUniaxialDamage`` and ``DegradingUniaxialWrapper``.
   #. Supports full ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``MAT_TAG_DegradingUniaxialWrapper``).

.. seealso::

   :doc:`Fatigue`, :doc:`MinMax`, :doc:`BoucWenMG`
