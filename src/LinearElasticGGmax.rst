.. include:: sub.txt

===========================
LinearElasticGGmax Material
===========================

.. _LinearElasticGGmax:

This command constructs an equivalent-linear multi-dimensional elastic soil material whose shear modulus degrades with equivalent shear strain according to a :math:`G/G_{\max}` modulus-reduction curve (either user-supplied or predefined Hardin-Drnevich, Vucetic-Dobry, or Darendeli curves), with optional Kelvin-Voigt viscous damping.

.. function:: nDMaterial('LinearElasticGGmax', matTag, G, K_or_nu, rho, curveType, <chi>, <*curveParams>)
   :noindex:

   ================================   ===========================================================================
   ``matTag`` |int|                   unique nDMaterial object tag
   ``G`` |float|                      small-strain (maximum) shear modulus :math:`G_{\max}`
   ``K_or_nu`` |float|                Poisson's ratio :math:`\nu` if ``-0.999 < K_or_nu < 0.5``; otherwise constant bulk modulus :math:`K_0`
   ``rho`` |float|                    mass density :math:`\rho`
   ``curveType`` |int|                modulus-reduction curve type:

                                      * ``0`` — user-defined interleaved ``(gamma, G/Gmax)`` pairs (at least 2 pairs)
                                      * ``1`` — Hardin & Drnevich (1972) hyperbolic curve
                                      * ``2`` — Vucetic & Dobry (1991) plasticity-index curve
                                      * ``3`` — Darendeli (2001) modified hyperbolic curve
   ``chi`` |float|                    optional Kelvin-Voigt viscous damping multiplier (default ``0.0``). For ``curveType=0``, if the remaining argument count is odd, the first value is parsed as ``chi`` followed by ``(gamma, G/Gmax)`` pairs.
   ``curveParams`` |listf|            for ``curveType=0``: interleaved ``gamma1, gg1, gamma2, gg2, ...`` pairs; for ``curveType=1, 2, 3``: up to three optional curve parameters ``p1, p2, p3``
   ================================   ===========================================================================

.. note::

   #. Supports both 3D (6-component Voigt strain/stress) and 2D plane-strain (3-component) elements automatically based on the input strain vector length.
   #. When ``K_or_nu`` is given as a bulk modulus :math:`K_0`, the bulk modulus remains constant while :math:`\mu = G_{\max}(G/G_{\max})` degrades and :math:`\lambda = K_0 - \tfrac{2}{3}\mu`. When given as Poisson's ratio :math:`\nu`, :math:`\lambda = \frac{2\mu\nu}{1-2\nu}`.
   #. Added in OpenSees PRs `#1667 <https://github.com/OpenSees/OpenSees/pull/1667>`__, `#1671 <https://github.com/OpenSees/OpenSees/pull/1671>`__, and `#1683 <https://github.com/OpenSees/OpenSees/pull/1683>`__.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   # User-defined G/Gmax curve (curveType = 0) with chi = 0.002
   ops.nDMaterial(
       'LinearElasticGGmax', 1, 1.0e5, 0.3, 1.9, 0,
       0.002,
       1e-5, 1.0,
       1e-4, 0.85,
       1e-3, 0.45,
       1e-2, 0.15,
   )

   # Predefined Hardin-Drnevich curve (curveType = 1)
   ops.nDMaterial('LinearElasticGGmax', 2, 1.0e5, 0.3, 1.9, 1, 0.0, 5.0e-4)

.. seealso::

   :doc:`elasticIsotropic`, :doc:`PressureIndependMultiYield`, :doc:`PressureDependMultiYield02`
