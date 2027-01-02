.. include:: sub.txt

===========================
 nDMaterial commands
===========================

.. function:: nDMaterial(matType, matTag, *matArgs)

   This command is used to construct an NDMaterial object which represents the stress-strain relationship at the gauss-point of a continuum element.

   ================================   ===========================================================================
   ``matType`` |str|                  material type
   ``matTag`` |int|                   material tag.
   ``matArgs`` |list|                 a list of material arguments, must be preceded with ``*``.
   ================================   ===========================================================================

For example,

.. code-block:: python

   matType = 'ElasticIsotropic'
   matTag = 1
   matArgs = [E, v]
   nDMaterial(matType, matTag, *matArgs)


Standard Models
---------------

The following contain information about available ``matType``:

#. :doc:`elasticIsotropic`
#. :doc:`elasticOrthotropic`
#. :doc:`J2Plasticity`
#. :doc:`DrunkerPrager`
#. :doc:`PlaneStress`
#. :doc:`PlaneStrain`
#. :doc:`MultiAxialCyclicPlasticity`
#. :doc:`BoundingCamClay`
#. :doc:`PlateFiber`
#. :doc:`FSAM`
#. :doc:`ManzariDafalias`
#. :doc:`PM4Sand`
#. :doc:`PM4Silt`
#. :doc:`StressDensityModel`
#. :doc:`AcousticMedium`
#. :doc:`ASDConcrete3D`
#. :doc:`FariaPlasticDamage`
#. :doc:`MCFTBeamFiber2d`
#. :doc:`MultiSurfCrack2D`
#. :doc:`ASDPlasticMaterial3D`
#. :doc:`BeamFiber`
#. :doc:`J2BeamFiber`
#. :doc:`J2BeamThread3d`
#. :doc:`J2CyclicBoundingSurface`
#. :doc:`Orthotropic`
#. :doc:`OrthotropicRAConcrete`
#. :doc:`Parallel3D`
#. :doc:`SAniSandMS`
#. :doc:`Series3D`
#. :doc:`SmearedSteelDoubleLayer`
#. :doc:`UVCmultiaxial`
#. :doc:`LinearElasticGGmax`


.. toctree::
   :maxdepth: 2
   :hidden:

   elasticIsotropic
   elasticOrthotropic
   J2Plasticity
   DrunkerPrager
   PlaneStress
   PlaneStrain
   MultiAxialCyclicPlasticity
   BoundingCamClay
   PlateFiber
   FSAM
   ManzariDafalias
   PM4Sand
   PM4Silt
   StressDensityModel
   AcousticMedium
   ASDConcrete3D
   FariaPlasticDamage
   MCFTBeamFiber2d
   MultiSurfCrack2D
   ASDPlasticMaterial3D
   BeamFiber
   J2BeamFiber
   J2BeamThread3d
   J2CyclicBoundingSurface
   Orthotropic
   OrthotropicRAConcrete
   Parallel3D
   SAniSandMS
   Series3D
   SmearedSteelDoubleLayer
   UVCmultiaxial
   LinearElasticGGmax


Tsinghua Sand Models
--------------------

#. :doc:`CycLiqCP`
#. :doc:`CycLiqCPSP`


.. toctree::
   :maxdepth: 2
   :hidden:

   CycLiqCP
   CycLiqCPSP


Materials for Modeling Concrete Walls
-------------------------------------


#. :doc:`PlateFromPlaneStress`
#. :doc:`PlateRebar`
#. :doc:`PlasticDamageConcretePlaneStress`
#. :doc:`FAM_CS`


.. toctree::
   :maxdepth: 2
   :hidden:

   PlateFromPlaneStress
   PlateRebar
   PlasticDamageConcretePlaneStress
   FAM_CS

Contact Materials for 2D and 3D
-------------------------------


#. :doc:`ContactMaterial2D`
#. :doc:`ContactMaterial3D`


.. toctree::
   :maxdepth: 2
   :hidden:

   ContactMaterial2D
   ContactMaterial3D

Wrapper material for Initial State Analysis
-------------------------------------------

#. :doc:`InitialStateAnalysisWrapper`
#. :doc:`InitStressNDMaterial`
#. :doc:`InitStrainNDMaterial`
#. :doc:`MinMaxNDMaterial`

.. toctree::
   :maxdepth: 2
   :hidden:

   InitialStateAnalysisWrapper
   InitStressNDMaterial
   InitStrainNDMaterial
   MinMaxNDMaterial

UC San Diego soil models
------------------------


#. :doc:`PressureIndependMultiYield`
#. :doc:`PressureDependMultiYield`
#. :doc:`PressureDependMultiYield02`
#. :doc:`PressureDependMultiYield03`


.. toctree::
   :maxdepth: 2
   :hidden:

   PressureIndependMultiYield
   PressureDependMultiYield
   PressureDependMultiYield02
   PressureDependMultiYield03


UC San Diego Saturated Undrained soil
-------------------------------------

#. :doc:`FluidSolidPorousMaterial`

.. toctree::
   :maxdepth: 2
   :hidden:

   FluidSolidPorousMaterial


nDMaterial Testing
------------------

#. :doc:`NDTest`
#. :doc:`NDTest_examples`

.. toctree::
   :maxdepth: 2
   :hidden:

   NDTest
   NDTest_examples
