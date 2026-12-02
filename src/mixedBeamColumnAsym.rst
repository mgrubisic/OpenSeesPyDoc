.. include:: sub.txt

==========================================
 Mixed Beam Element (Asymmetric Sections)
==========================================

.. function:: element('mixedBeamColumnAsym', eleTag, iNode, jNode, transfTag, integrTag, <'-shearCenter', y0, z0>, <'-mass', massDens>, <'-doRayleigh', rFlag>)
   :noindex:

   This command is used to construct a **MixedBeamColumnAsym3d** element object, which is suitable for modeling flexural, flexural-torsionl and torsional buckling of members with asymmetric section such as angles and tees. It can also be used to model members with doublely-symmetric sections. The corotational total Lagrangian method is used to capture the axial-flexural-torsional interaction behavior, while the fiber section method is used for modeling material nonlinearity. The fibers and coordinates of the shear center should be defined with respect to the principal axes of the section. This element can represent a nonlinear curvature field within the element. Note that warping is not considered in this element.

   For more information about the element formulation, please refer to the references at the end of this page.

   For 3D problems:

.. figure:: /_static/mixedBeamColumnAsym/dispBeamColumnAsym_Fig1.jpg
    :align: center
    :figclass: align-center
    :scale: 25

    Fig. 1: Coordinate systems for members with asymmetric sections (CC': centroidal axis, SS': shear center axis)

The required arguments are:

=====================   ==============================================================================
``eleTag`` |int|        unique element object tag
``iNode jNode`` |int|   end nodes
``transfTag`` |int|     identifier for previously-defined coordinate-transformation (CrdTransf) object
``integrTag`` |int|     identifier for previously-defined beam integration object
=====================   ==============================================================================

The optional arguments are:

==================================   ===========================================================================================================
``'-shearCenter', y0, z0`` |float|   coordinates of the shear center S w.r.t. the centroid C and the principal axes (Fig. 1) (default y0=z0=0.0)
``'-mass', massDens`` |float|        element mass per unit length (optional: default = 0.0)
``'-cMass'``                         form a consistent mass matrix (optional: default = lumped)
==================================   ===========================================================================================================

NOTES: 
    #. For asymmetric sections, y0 and z0 should be passed to the fiber section object using the FiberAsym command. In Python, it is like: ``section('FiberAsym', secTag, y0, z0, '-GJ', GJ)``, followed by the ``fiber`` commands.

Example
^^^^^^^

The following codes construct Example 4.2 in Du and Hajjar (2021). The libraries can be found from the OpenSeesWiki. The definition of the angle section (L3x2x0_25.tcl) is not provided here, but the mesh information is shown in the following Python code. Note that in order for clarity the mesh here is coarser than that used in Du and Hajjar (2021).

.. code-block:: python

   # --------------------------------------------------------------------------------------------------
   # 3D Steel L-section beam subjected to compressive load on shear center
   # Xinlong Du, 5/31/2021
   # Mixed beam-column element for asymmetric sections
   # --------------------------------------------------------------------------------------------------
   #from openseespy.opensees import *
   from opensees import *
   import numpy as np
   import matplotlib.pyplot as plt
   import os
   # SET UP ----------------------------------------------------------------------------
   wipe()
   model('basic', '-ndm', 3, '-ndf', 6)
   # units
   inch = 1.0;
   kip = 1.0;
   sec = 1.0;
   # Dependent units
   sq_in = inch*inch;
   ksi = kip/sq_in;
   ft = 12.0*inch;
   in4 = inch**4;
   dataDir = 'Data';
   #os.mkdir(dataDir);
   # define GEOMETRY ------------------------------------------------------------------
   for i in range(1,8):
       node(i,-9.2+9.2*i,0.0,0.0)
   # define boundary conditions
   fix(1, 1, 1, 1, 1, 1, 1);    
   StartNode = 1;
   EndNode = 7;
   # Define  SECTIONS -------------------------------------------------------------
   ColSecTag = 1;
   # define MATERIAL properties 
   Es = 27910.0*ksi;        # Steel Young's Modulus
   nu = 0.3;
   Gs = Es/2./(1+nu);  # Torsional stiffness Modulus
   matID = 1;
   uniaxialMaterial('Elastic', matID, Es);
   # SECTION properties
   J = 0.02473958*in4;
   Gj = Gs*J;
   z0 = 0.64625474*inch;
   y0 = -0.68720012*inch;
   section('FiberAsym', ColSecTag, y0, z0, '-GJ', Gj);
   fiber(-0.6872,  0.6463, 0.0625, matID);
   fiber(-0.5864,  0.4175, 0.0625, matID);
   fiber(-0.4857,  0.1887, 0.0625, matID);
   fiber(-0.3849, -0.0401, 0.0625, matID);
   fiber(-0.2841, -0.2689, 0.0625, matID);
   fiber(-0.1834, -0.4977, 0.0625, matID);
   fiber(-0.0826, -0.7265, 0.0625, matID);
   fiber( 0.0182, -0.9553, 0.0625, matID);
   fiber( 0.1189, -1.1841, 0.0625, matID);
   fiber( 0.2197, -1.4129, 0.0625, matID);
   fiber( 0.3205, -1.6417, 0.0625, matID);
   fiber( 0.4212, -1.8705, 0.0625, matID);
   fiber( -0.4584, 0.7470, 0.0625, matID);
   fiber( -0.2296, 0.8478, 0.0625, matID);
   fiber( -0.0008, 0.9486, 0.0625, matID);
   fiber( 0.2280,  1.0493, 0.0625, matID);
   fiber( 0.4568,  1.1501, 0.0625, matID);
   fiber( 0.6856,  1.2509, 0.0625, matID);
   fiber( 0.9143,  1.3516, 0.0625, matID);
   # define ELEMENTS-----------------------------------------------------------------------------------------------
   # set up geometric transformations of element
   ColTransfTag = 1; # all members
   vecxz=[0.0, 0.0, 1.0];
   geomTransf('Corotational', ColTransfTag, *vecxz);    #define geometric transformation: performs a corotational geometric transformation
   # Define Beam-Column Elements
   numIntgrPts = 5;    # number of Gauss integration points
   beamIntTag = 1;
   beamIntegration("Legendre",  beamIntTag, ColSecTag, numIntgrPts)
   for i in range (1,EndNode):
       elemID = i;
       nodeI = i;
       nodeJ = i+1;
       element('mixedBeamColumnAsym', elemID, *[nodeI, nodeJ], ColTransfTag, beamIntTag,'-shearCenter', *[y0, z0]);
   # Define RECORDERS -------------------------------------------------------------
   recorder('Node', '-file', f'{dataDir}/DispMB6.out', '-time', '-node', *[EndNode], '-dof', *[1, 2, 3, 4, 5, 6,], 'disp');
   recorder('Node', '-file', f'{dataDir}/ReacMB6.out', '-time', '-node', *[StartNode], '-dof', *[1, 2, 3, 4, 5, 6,], 'reaction');
   #------------------------------------------------------------- 
   N = 15.0;
   timeSeries('Linear',1);
   pattern('Plain', 2, 1);
   load(EndNode, *[-N, 0.0, 0.0, 0.0, 0.0, 0.0]); 
   # define ANALYSIS PARAMETERS
   #------------------------------------------------------------------------------------
   constraints('Plain'); # how it handles boundary conditions
   numberer('Plain');       # renumber dof's to minimize band-width 
   system('BandGeneral');# how to store and solve the system of equations in the analysis
   test('NormDispIncr', 1.0e-08, 1000); # determine if convergence has been achieved at the end of an iteration step
   algorithm('Newton');
   Dincr = -0.01;
                                     #Node,  dof, 1st incr, Jd,  min,   max
   integrator('DisplacementControl', EndNode, 1,   Dincr,    1,  Dincr, -0.01);
   analysis('Static');    # define type of analysis static or transient
   analyze(7000);
   print('Finished')

**REFERENCES:**

#. Du, X., & Hajjar, J. F. (2021). Three-dimensional nonlinear mixed 6-DOF beam element for thin-walled members. Thin-Walled Structures, 164, 107817.

Code developed by: `Xinlong Du <https://github.com/dxl9838/>`__ (Northeastern University).
