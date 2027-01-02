.. include:: sub.txt

==================
 element commands
==================

.. function:: element(eleType, eleTag, *eleNodes, *eleArgs)

   Create a OpenSees element.

   ================================   ===========================================================================
   ``eleType`` |str|                  element type
   ``eleTag`` |int|                   element tag.
   ``eleNodes`` |listi|               a list of element nodes, must be preceded with ``*``.
   ``eleArgs`` |list|                 a list of element arguments, must be preceded with ``*``.
   ================================   ===========================================================================

For example,

.. code-block:: python

   eleType = 'truss'
   eleTag = 1
   eleNodes = [iNode, jNode]
   eleArgs = [A, matTag]
   element(eleType, eleTag, *eleNodes, *eleArgs)



The following contain information about available ``eleType``:

Zero-Length Element
--------------------

#. :doc:`ZeroLength`
#. :doc:`zeroLengthND`
#. :doc:`zeroLengthSection`
#. :doc:`CoupledZeroLength`
#. :doc:`zeroLengthContact`
#. :doc:`zeroLengthContact2D`
#. :doc:`zeroLengthContactNTS2D`
#. :doc:`zeroLengthInterface2D`
#. :doc:`zeroLengthImpact3D`


.. toctree::
   :maxdepth: 2
   :hidden:

   ZeroLength
   zeroLengthND
   zeroLengthSection
   CoupledZeroLength
   zeroLengthContact
   zeroLengthContact2D
   zeroLengthContactNTS2D
   zeroLengthInterface2D
   zeroLengthImpact3D


Truss Elements
--------------

#. :doc:`trussEle`
#. :doc:`corotTruss`
#. :doc:`Truss2`
#. :doc:`InertiaTruss`

.. toctree::
   :maxdepth: 2
   :hidden:

   trussEle
   corotTruss
   Truss2
   InertiaTruss


Beam-Column Elements
--------------------

#. :doc:`elasticBeamColumn`
#. :doc:`ModElasticBeam2d`
#. :doc:`ModElasticBeam3d`
#. :doc:`ElasticTimoshenkoBeam`
#. :doc:`beamWithHinges`
#. :doc:`dispBeamColumn`
#. :doc:`ForceBeamColumn`
#. :doc:`nonlinearBeamColumn`
#. :doc:`dispBeamColumnInt`
#. :doc:`MVLEM`
#. :doc:`SFI_MVLEM`
#. :doc:`pipe`
#. :doc:`curvedPipe`
#. :doc:`dispBeamColumnAsym`
#. :doc:`mixedBeamColumnAsym`
#. :doc:`gradientInelasticBeamColumn`
#. :doc:`MEFI`
#. :doc:`ExactFrame3d`
#. :doc:`ShearFrame3d`
#. :doc:`PrismFrame3d`
#. :doc:`ForceFrame3d`
#. :doc:`MixedFrame3d`
#. :doc:`PlasticFrame`

      
.. toctree::
   :maxdepth: 2
   :hidden:

   elasticBeamColumn
   ModElasticBeam2d
   ModElasticBeam3d
   ElasticTimoshenkoBeam
   beamWithHinges
   dispBeamColumn
   ForceBeamColumn
   nonlinearBeamColumn
   dispBeamColumnInt
   MVLEM
   SFI_MVLEM
   pipe
   curvedPipe
   dispBeamColumnAsym
   mixedBeamColumnAsym
   gradientInelasticBeamColumn
   MEFI
   ExactFrame3d
   ShearFrame3d
   PrismFrame3d
   ForceFrame3d
   MixedFrame3d
   PlasticFrame


Joint Elements
--------------

#. :doc:`beamColumnJoint`
#. :doc:`ElasticTubularJoint`
#. :doc:`Joint2D`
#. :doc:`Inno3DPnPJoint`
#. :doc:`LehighJoint2D`


.. toctree::
   :maxdepth: 2
   :hidden:

   beamColumnJoint
   ElasticTubularJoint
   Joint2D
   Inno3DPnPJoint
   LehighJoint2D

Link Elements
-------------

#. :doc:`twoNodeLink`
#. :doc:`twoNodeLinkSection`

      
.. toctree::
   :maxdepth: 2
   :hidden:

   twoNodeLink
   twoNodeLinkSection



Bearing Elements
----------------

#. :doc:`elastomericBearingPlasticity`
#. :doc:`elastomericBearingBoucWen`
#. :doc:`flatSliderBearing`
#. :doc:`singleFPBearing`
#. :doc:`TFP`
#. :doc:`TripleFrictionPendulum`
#. :doc:`multipleShearSpring`
#. :doc:`KikuchiBearing`
#. :doc:`YamamotoBiaxialHDR`
#. :doc:`ElastomericX`
#. :doc:`LeadRubberX`
#. :doc:`LeadRubberY`
#. :doc:`HDR`
#. :doc:`RJWatsonEqsBearing`
#. :doc:`FPBearingPTV`
#. :doc:`TripleFrictionPendulumX`

      
.. toctree::
   :maxdepth: 2
   :hidden:

   elastomericBearingPlasticity
   elastomericBearingBoucWen
   flatSliderBearing
   singleFPBearing
   TFP
   TripleFrictionPendulum
   multipleShearSpring
   KikuchiBearing
   YamamotoBiaxialHDR
   ElastomericX
   LeadRubberX
   LeadRubberY
   HDR
   RJWatsonEqsBearing
   FPBearingPTV
   TripleFrictionPendulumX

Quadrilateral Elements
----------------------


#. :doc:`quad`
#. :doc:`ShellMITC4`
#. :doc:`ShellDKGQ`
#. :doc:`ShellDKGT`
#. :doc:`ShellNLDKGQ`
#. :doc:`ShellNLDKGT`
#. :doc:`ShellNL`
#. :doc:`bbarQuad`
#. :doc:`enhancedQuad`
#. :doc:`SSPquad`
#. :doc:`MVLEM_3D`
#. :doc:`SFI_MVLEM_3D`
#. :doc:`ASDShellQ4`
#. :doc:`IGAShellMITC9`
#. :doc:`HeterosisPlate`

.. toctree::
   :maxdepth: 2
   :hidden:

   quad
   ShellMITC4
   ShellDKGQ
   ShellDKGT
   ShellNLDKGQ
   ShellNLDKGT
   ShellNL
   bbarQuad
   enhancedQuad
   SSPquad
   MVLEM_3D
   SFI_MVLEM_3D
   ASDShellQ4
   IGAShellMITC9
   HeterosisPlate


Triangular Elements
-------------------

#. :doc:`tri31`
#. :doc:`ASDShellT3`
#. :doc:`ShellANDeS`
#. :doc:`ShellDKMT`

.. toctree::
   :maxdepth: 2
   :hidden:

   tri31
   ASDShellT3
   ShellANDeS
   ShellDKMT


Brick Elements
--------------

#. :doc:`stdBrick`
#. :doc:`Brick02`
#. :doc:`bbarBrick`
#. :doc:`20NodeBrick`
#. :doc:`SSPbrick`
#. :doc:`TotalLagrangianFD8NodeBrick`
#. :doc:`TotalLagrangianFD20NodeBrick`


.. toctree::
   :maxdepth: 2
   :hidden:

   stdBrick
   Brick02
   bbarBrick
   20NodeBrick
   SSPbrick
   TotalLagrangianFD8NodeBrick
   TotalLagrangianFD20NodeBrick


Tetrahedron Elements
--------------------

#. :doc:`FourNodeTetrahedron`
#. :doc:`TenNodeTetrahedron`

      
.. toctree::
   :maxdepth: 2
   :hidden:

   FourNodeTetrahedron
   TenNodeTetrahedron


UC San Diego u-p element (saturated soil)
-----------------------------------------

#. :doc:`quadUP`
#. :doc:`brickUP`
#. :doc:`bbarQuadUP`
#. :doc:`bbarBrickUP`
#. :doc:`NineFourNodeQuadUP`
#. :doc:`TwentyEightNodeBrickUP`


      
.. toctree::
   :maxdepth: 2
   :hidden:

   quadUP
   brickUP
   bbarQuadUP
   bbarBrickUP
   NineFourNodeQuadUP
   TwentyEightNodeBrickUP

Other u-p elements
------------------

#. :doc:`SSPquadUP`
#. :doc:`SSPbrickUP`
#. :doc:`Tri31UP`
#. :doc:`SSPtetUP`
#. :doc:`TenNodeTetrahedronUP`

      
.. toctree::
   :maxdepth: 2
   :hidden:

   SSPquadUP
   SSPbrickUP
   Tri31UP
   SSPtetUP
   TenNodeTetrahedronUP

Contact Elements
----------------

#. :doc:`SimpleContact2D`
#. :doc:`SimpleContact3D`
#. :doc:`BeamContact2D`
#. :doc:`BeamContact3D`
#. :doc:`BeamEndContact3D`
#. :doc:`zeroLengthContactASDimplex`


.. toctree::
   :maxdepth: 2
   :hidden:

   SimpleContact2D
   SimpleContact3D
   BeamContact2D
   BeamContact3D
   BeamEndContact3D
   zeroLengthContactASDimplex


Cable Elements
--------------

#. :doc:`CatenaryCable`

.. toctree::
   :maxdepth: 2
   :hidden:

   CatenaryCable


PFEM Elements
--------------

#. :doc:`PFEMElementBubble`
#. :doc:`PFEMElementCompressible`

.. toctree::
   :maxdepth: 2
   :hidden:

   PFEMElementBubble
   PFEMElementCompressible
      
Misc.
-----

#. :doc:`SurfaceLoad`
#. :doc:`VS3D4`
#. :doc:`AC3D8`
#. :doc:`ASI3D8`
#. :doc:`AV3D4`
#. :doc:`MasonryPanel`
#. :doc:`ASDEmbeddedNodeElement`
#. :doc:`ASDAbsorbingBoundary`
#. :doc:`PML`
#. :doc:`RockingBC`
#. :doc:`E_SFI`
#. :doc:`E_SFI_MVLEM_3D`
#. :doc:`FSIFluidBoundaryElement2D`
#. :doc:`FSIFluidElement2D`
#. :doc:`FSIInterfaceElement2D`
#. :doc:`SensitivityElements`


.. toctree::
   :maxdepth: 2
   :hidden:

   SurfaceLoad
   VS3D4
   AC3D8
   ASI3D8
   AV3D4
   MasonryPanel
   ASDEmbeddedNodeElement
   ASDAbsorbingBoundary
   PML
   RockingBC
   E_SFI
   E_SFI_MVLEM_3D
   FSIFluidBoundaryElement2D
   FSIFluidElement2D
   FSIInterfaceElement2D
   SensitivityElements


Model Generation Utilities
--------------------------

#. :doc:`ShallowFoundationGen`

.. toctree::
   :maxdepth: 2
   :hidden:

   ShallowFoundationGen
