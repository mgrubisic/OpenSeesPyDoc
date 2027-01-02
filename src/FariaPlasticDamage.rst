.. include:: sub.txt

=============================
FariaPlasticDamage nDMaterial
=============================

This command constructs a 3D plastic-damage concrete constitutive model (``FariaPlasticDamage3d``, Faria-Oliver-Cervera 1998 formulation, ported from Xara) with spectral decomposition of effective stress into tensile and compressive parts, separate tensile (:math:`d^+`) and compressive (:math:`d^-`) scalar damage variables, and irreversible plastic strain accumulation.

.. function:: nDMaterial('FariaPlasticDamage', matTag, E, nu, Ft, Fc, <beta>, <Ap>, <An>, <Bn>, <rho>, <'-scale_peak'>)
   :noindex:

   =============================   ===========================================================================
   ``matTag`` |int|                unique nDMaterial tag
   ``E`` |float|                   Young's modulus
   ``nu`` |float|                  Poisson's ratio
   ``Ft`` |float|                  uniaxial tensile strength (positive)
   ``Fc`` |float|                  uniaxial compressive yield or peak strength (magnitude)
   ``beta`` |float|                plastic deformation rate parameter (optional, default ``0.6``)
   ``Ap`` |float|                  tensile damage softening parameter :math:`A^+` (optional, default ``0.5``)
   ``An`` |float|                  compressive damage parameter :math:`A^-` (optional, default ``2.0``)
   ``Bn`` |float|                  compressive damage exponent :math:`B^-` (optional, default ``0.75``)
   ``rho`` |float|                 mass density (optional, default ``0.0``)
   ``'-scale_peak'`` |str|         optional flag: interpret ``Fc`` as peak compressive strength and automatically solve for the corresponding initial compressive yield threshold
   =============================   ===========================================================================

.. code-block:: python

   ops.nDMaterial(
       'FariaPlasticDamage', 1,
       30000.0, 0.2, 3.0, 30.0,
       0.6, 0.5, 2.0, 0.75, 2.4e-9,
       '-scale_peak',
   )

.. note::

   #. Also available under the aliases ``FariaPlasticDamage3d``, ``Faria1998`` (OpenSees-GRIT), and ``PlasticDamageConcrete``.
   #. Parameters may also be passed via keyword flags (``'-E'``, ``'-nu'``, ``'-Ft'``, ``'-Fc'``, ``'-beta'``, ``'-Ap'``, ``'-An'``, ``'-Bn'``, ``'-rho'``).
   #. Compatible with 3D solid elements (e.g. :doc:`Brick02`, :doc:`stdBrick`) and automatically wraps into ``PlaneStress``, ``PlaneStrain``, ``PlateFiber``, and ``BeamFiber`` states via ``NDMaterial::getCopy(type)``.
   #. Supports element material recorders ``'stress'``, ``'strain'``, ``'damage'`` (returns ``[dp, dn]``), and ``'isElastic'``.
   #. Supports ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``ND_TAG_FariaPlasticDamage3d``).

.. seealso::

   :doc:`ASDConcrete3D`, :doc:`PlasticDamageConcretePlaneStress`, :doc:`Brick02`
