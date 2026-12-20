.. include:: sub.txt

===========
 SteelDRCV
===========

.. function:: uniaxialMaterial('SteelDRCV', matTag, Es, fy, eu, fu, esh, <'-Psh', Psh>, <'-shPoint', esh1, fsh1>, <'-omegaFactor', omegaFac>, <'-fractStrain', efract>, <'-bausch', bauschType>, <'-stiffOutput', stiffOpt>, <'-viscousDamper', kf, np_visc>, <'-Dfu', Dfu>, <'-lambda', lam>, <'-np', np>, <'-EuAsy', EuAsy>)
   :noindex:

   This command constructs a rate-dependent Dodd-Restrepo-Carreño uniaxial steel material (``SteelDRCV``) with optional quadrant-dependent pinching for bond-slip stiffness degradation and an additive Voigt-type viscous overstress for strain-rate effects.

   =========================================   ===========================================================================
   ``matTag`` |int|                            integer tag identifying the material
   ``Es`` |float|                              initial elastic modulus
   ``fy`` |float|                              yield strength (engineering stress)
   ``eu`` |float|                              ultimate strain at peak stress (engineering strain)
   ``fu`` |float|                              ultimate tensile strength (engineering stress)
   ``esh`` |float|                             strain at onset of strain hardening (engineering strain)
   ``'-Psh', Psh`` |float|                     exponent defining the strain-hardening backbone curve (optional, default = ``3.0``; overridden if ``'-shPoint'`` is specified)
   ``'-shPoint', esh1, fsh1`` |float|          coordinates of an intermediate point on the strain-hardening curve used to compute ``Psh`` automatically (optional)
   ``'-omegaFactor', omegaFac`` |float|        Bauschinger curve area scaling factor (optional, default = ``1.0``; alias ``'-omegaFac'``)
   ``'-fractStrain', efract`` |float|          post-necking fracture strain at which stress drops to zero (optional, default = ``-1.0``, disabled)
   ``'-bausch', bauschType`` |int|             Bauschinger curve formulation (optional, default = ``1``):

                                               * ``0``: original iterative Dodd-Restrepo formulation
                                               * ``1``: closed-form cubic rational Bezier curve (default)
                                               * ``2``: NURBS formulation
   ``'-stiffOutput', stiffOpt`` |int|          stiffness returned by ``getTangent()`` (optional, default = ``0``):

                                               * ``0``: consistent tangent stiffness (default)
                                               * ``1``: secant stiffness
                                               * ``2``: initial elastic modulus ``Es``
   ``'-viscousDamper', kf, np_visc`` |float|   Voigt-type viscous overstress parameters :math:`\sigma_v = \operatorname{sgn}(\dot{\varepsilon})\,k_f\,|\dot{\varepsilon}|^{n_{p,\mathrm{visc}}}` (optional, default: ``kf = 125.0``, ``np_visc = 0.75``; active only during transient analysis when ``dt > 0``; set ``kf = 0.0`` to disable rate effects)
   ``'-Dfu', Dfu`` |float|                     length of the linear unloading branch as a multiple of ``fy`` (optional, default = ``1.0``)
   ``'-lambda', lam`` |float|                  pinching curvature factor governing bond-slip stiffness degradation (optional, default = ``1.5``, typical range ``0.5`` to ``2.5``; set ``0.0`` to disable pinching)
   ``'-np', np`` |float|                       pinching sharpness exponent (optional, default = ``2.0``, typical range ``0.5`` to ``3.5``)
   ``'-EuAsy', EuAsy`` |float|                 asymptotic unloading-modulus ratio :math:`E_u / E_s` for large plastic strains, must lie in ``[0.60, 1.0]`` (optional, default = ``0.80``; ``0.82`` closely recovers Restrepo-Posada Eq. 2.50)
   =========================================   ===========================================================================

.. note::

   * **Quasi-static vs. dynamic behavior:** The viscous overstress term uses the global analysis time step ``ops_Dt`` set by transient ``analyze(N, dt)`` calls. In static analyses (``ops_Dt == 0``) or standalone material tests (:doc:`testUniaxialMaterial`), the viscous term is zero.
   * **Recovery of ``SteelDRC``:** Setting ``'-viscousDamper', 0.0, 0.75``, ``'-lambda', 0.0``, and ``'-EuAsy', 0.82`` recovers the cyclic response of ``SteelDRC`` closely, with added :math:`C^1` Hermite smoothing at yield and strain-hardening onset.
   * **Parallel / database support:** ``SteelDRCV`` implements ``sendSelf``/``recvSelf`` and is registered in ``FEM_ObjectBrokerAllClasses`` (compatible with ``OpenSeesMP`` and ``save``/``restore``).

Example
^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # Rate-dependent reinforcing steel with cyclic pinching (MPa units)
   ops.uniaxialMaterial(
       'SteelDRCV', 1,
       196000.0, 519.0, 0.122, 707.0, 0.011,
       '-Psh', 3.5,
       '-omegaFactor', 0.93,
       '-bausch', 1,
       '-stiffOutput', 0,
       '-viscousDamper', 125.0, 0.75,
       '-lambda', 1.5,
       '-np', 0.8,
       '-EuAsy', 0.80,
   )

Code Developed by: **Juan Fernando Velasquez Bedoya** (Universidad Nacional de Colombia, Facultad de Minas), extending ``SteelDRC`` by **Rodrigo Carreno** and **Jose Restrepo** (UC San Diego).

References
^^^^^^^^^^

#. Dodd, L.L. and Restrepo-Posada, J.I. (1995). "Model for predicting cyclic behavior of reinforcing steel." *Journal of Structural Engineering*, 121(3), 433-445.
#. Carreno, R., Lotfizadeh, K.H., Conte, J.P., and Restrepo, J.I. (2020). "Material model parameters for the Giuffre-Menegotto-Pinto uniaxial steel stress-strain model." *Journal of Structural Engineering*, 146(2), 04019205.
