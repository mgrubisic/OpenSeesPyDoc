.. include:: sub.txt

==============
 MEFI Element
==============

.. function:: element('MEFI', eleTag, iNode, jNode, kNode, lNode, numFib, '-width', *widths, '-sec', *secTags)
   :noindex:

   The two dimensional Membrane Fiber element (MEFI_2D), is described by four nodes, each containing three degrees of freedom (DOFs), two translations, and one in-plane rotation (drilling) DOF, 
   which incorporates a blended interpolation function for the displacements over the element. The element formulation accommodates the quadrature points and weights of the 
   classical finite element formulation of membrane elements to resemble strips (fibers), similarly to macroscopic elements.

   .. figure:: figures/MEFI/MEFI_Element.jpg
       :align: center
       :figclass: align-center
       :width: 1000px
       :name: MEFI_FIG

       MEFI_2D Element: (a) Element idealization; (b) Interpolation function at bottom and top edges; (c) Interpolation function at left and right edges.

   This command is used to construct a MEFI element object for two-dimensional problems (``-ndm 2 -ndf 3``).

   =================================   =======================================================
   ``eleTag`` |int|                    unique element object tag
   ``iNode jNode kNode lNode`` |int|   element node tags defined in counterclockwise direction
   ``numFib`` |int|                    number of element macro-fibers
   ``widths`` |listf|                  a list of *numFib* macro-fiber widths
   ``secTags`` |listi|                 a list of *numFib* macro-fiber section tags
   =================================   =======================================================

The three-dimensional Membrane Fiber element (MEFI_3D) is a four-node element with six degrees of freedom (DOFs) per node: three translational DOFs and three rotational DOFs.
The in-plane response is based on the MEFI_2D formulation, whereas the out-of-plane response is based on Kirchhoff plate theory with four integration points per element. 
Both behaviors are formulated independently, providing an uncoupled representation of membrane and bending actions in reinforced concrete walls.

.. figure:: figures/MEFI/MEFI3D_Element.JPG
    :align: center
    :figclass: align-center
    :width: 1000px
    :name: MEFI3D_FIG
    
    MEFI_3D Element: (a) Element idealization; (b) In-plane behavior based on the MEFI_2D formulation; (c) Out-of-plane behavior based on Kirchhoff plate theory.

This command is used to construct a MEFI element object for three-dimensional problems (``-ndm 3 -ndf 6``).
  
.. code-block:: python

   ops.element('MEFI', eleTag, iNode, jNode, kNode, lNode, numFib, '-width', *widths, '-sec', *secTags, <'-thickMod', thickMod>, <'-poisson', poisson>)

=================================   =================================================================================
``eleTag`` |int|                    unique element object tag
``iNode jNode kNode lNode`` |int|   element node tags defined in counterclockwise direction
``numFib`` |int|                    number of element macro-fibers
``widths`` |listf|                  a list of *numFib* macro-fiber widths
``secTags`` |listi|                 a list of *numFib* macro-fiber section tags
``thickMod`` |float|                thickness modification factor for out-of-plane bending (optional, default = 0.63)
``poisson`` |float|                 Poisson's ratio for out-of-plane bending (optional; default = 0.25)
=================================   =================================================================================

The following recorders are available with the MEFI element.

=================================================================================================================================================   ===
``forces`` element global forces                                                                                                                    ...
``stresses`` element stresses                                                                                                                       ...
``strains`` element strains                                                                                                                         ...
``RCPanel fibTag Response`` returns material Response for a fibTag-th panel (1 ≤ fibTag ≤ numFib). For available Response(s) refer to material   ...
=================================================================================================================================================   ===
   
.. admonition:: Notes

   | 1. The MEFI element shall be used in domain defined with ``-ndm 2 -ndf 3`` or ``-ndm 3 -ndf 6``.
   | 2. ``widths`` and ``secTags`` must have length ``numFib``.
   | 3. Nodes must be defined in counterclockwise order.
   | 4. The sum of ``widths`` should equal the element width.
   | 5. For additional information please visit `MEFI GitHub Page <https://github.com/carloslopezolea/MEFI>`__
   
.. admonition:: Command Example

   The following example constructs a MEFI element with tag **1** between nodes **1, 2, 3, 4**, with **8** macro-fibers. Each macro-fiber has width **1** and material tag **1**.  

   .. code-block:: python

      element('MEFI', 1, 1, 2, 3, 4, 8, '-width', 1, 1, 1, 1, 1, 1, 1, 1, '-sec', 1, 1, 1, 1, 1, 1, 1, 1)      
   
.. admonition:: Pushover Example 

   The following example creates a pushover analysis for a reinforced concrete wall. The example is based on specimen RW-A20-P10-S38 tested by Tran and Wallace (`2012 <https://escholarship.org/uc/item/1538q2p8>`__).

**REFERENCES:**

#. López, C. N., Rojas, F., & Massone, L. M. (2022). Membrane fiber element for reinforced concrete walls – the benefits of macro and micro modeling approaches. Engineering Structures, 254, 113819. (`link <https://www.sciencedirect.com/science/article/abs/pii/S0141029621018897>`__).
#. Suquillo, B., Rojas, F., López, C. et al. MEFI-3D: a membrane fiber element for non-planar reinforced concrete structural walls. Bull Earthquake Eng 24, 211–238 (2026). (`link <https://link.springer.com/article/10.1007/s10518-025-02204-y>`__).

**Code Developed by:** `C. N. López <mailto:carloslopezolea@ug.uchile.cl>`_
