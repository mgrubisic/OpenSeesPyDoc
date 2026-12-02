.. include:: sub.txt

==========================================
 ASDAbsorbingBoundary Element (2D and 3D)
==========================================

.. function:: element('ASDAbsorbingBoundary2D', tag, n1, n2, n3, n4, G, v, rho, thickness, btype, <'-fx', tsxTag>, <'-fy', tsyTag>)
              element('ASDAbsorbingBoundary3D', tag, n1, n2, n3, n4, n5, n6, n7, n8, G, v, rho, btype, <'-fx', tsxTag>, <'-fy', tsyTag>, <'-fz', tszTag>)
   :noindex:

   .. comment (figure ASDAbsorbingBoundary_Video.gif omitted: file too large, see the official OpenSees documentation)
      :align: center
      :figclass: align-center

   | This command is used to construct an ASDAbsorbingBoundary2D or ASDAbsorbingBoundary3D  object.
   | The ASDAbsorbingBoundary2D is a 4-node quadrilateral element, while the ASDAbsorbingBoundary3D is a 8-node hexaedron element.
   | This elements can be used as an extra layer at the boundaries of a soil domain to avoid wave reflections which typically arise with fixed boundaries.

   ==============================================   ===================================================================================================
   ``tag`` |int|                                    unique integer tag identifying element object.
   ``n1 n2 n3 n4 n5 n6 n7 n8`` 4 (or 8) |integer|   the 4 (or 8) nodes defining the element.
   ``G`` |float|                                    the shear modulus.
   ``v`` |float|                                    the Poisson's ratio.
   ``rho`` |float|                                  the mass density.
   ``thickness`` |float|                            the thickness in 2D problems.
   ``btype`` |str|                                  a string defining the boundary type. See **Note 2**
   ``-fx`` |str|                                    optional flag. if provided, the user should provide the velocity time-series along the X direction.
   ``tsxTag`` |int|                                 optional, mandatory if -fx is provided. the tag of the time-series along the X direction.
   ``-fy`` |str|                                    optional flag. if provided, the user should provide the velocity time-series along the Y direction.
   ``tsyTag`` |int|                                 optional, mandatory if -fy is provided. the tag of the time-series along the Y direction.
   ``-fz`` |str|                                    optional flag. if provided, the user should provide the velocity time-series along the Z direction.
   ``tszTag`` |int|                                 optional, mandatory if -fz is provided. the tag of the time-series along the Z direction.
   ==============================================   ===================================================================================================

Theory
^^^^^^

| When modelling a soil, only a portion of it is modelled, using artificial boundaries around it.
  Fixed conditions at these artificial boundaries are fine in static problems, but in dynamic problems they will reflect outgoing propagating waves.
  This problem can be avoided using a large portion of the model, which is impractical due to excessive computational efforts.
  Another solution is to adopt special boundary conditions which are able to absorb outgoing waves.
| This element has been implemented following the work described in [Nielsen2006]_ for the 2D case, and properly extended for the 3D case.
  For a detailed theory explanation, please refer to [Nielsen2006]_ and the references therein.
| In summary, this element can be seen as an assembly of many components:

    * **F**: The Free-Field element, required to compute the free-field solution in parallel with the main model.
    * **D**: The Lysmer-Kuhlemeyer dashpots, required to absorb outgoing waves.
    * **T**: The boundary tractions transferred from the Free-Field to the Soil domain, required to impose the free-field solution to the boundaries of the main model.

.. figure:: /_static/ASDAbsorbingBoundary/ASDAbsorbingBoundary_Theory.png
   :align: center
   :figclass: align-center

   Sketch of the absorbing (macro) element in 2D problems.

Usage Notes
^^^^^^^^^^^

.. admonition:: Note 1

   The element should have the standard node-numbering to ensure a proper positive jacobian.
   
   .. figure:: /_static/ASDAbsorbingBoundary/ASDAbsorbingBoundary_Mesh.png
      :align: center
      :figclass: align-center
      
      Node numbering.

.. admonition:: Note 2

   The behavior of the element changes based on the side of the model it belongs to. The btype argument defines the boundary type of the element.
   It is a string made of a combination of characters. Each character describes a side of the model:
      
      * **B** = Bottom
      * **L** = Left
      * **R** = Right
      * **F** = Front (only for 3D problems)
      * **K** = Back (only for 3D problems)
   
   | For a 2D problem you can have the following valid combinations: **B**, **L**, **R**, **BL**, **BR**
   | For a 3D problem you can have the following valid combinations: **B**, **L**, **R**, **F**, **K**, **BL**, **BR**, **BF**, **BK**, **LF**, **LK**, **RF**, **RK**, **BLF**, **BLK**, **BRF**, **BRK**

   .. figure:: /_static/ASDAbsorbingBoundary/ASDAbsorbingBoundary_btype.png
      :align: center
      :figclass: align-center
      
      Exploded-view: Boundary Type Codes for 2D (left) and 3D (right) problems.

.. admonition:: Note 3
   
   | The element works in two stages.
   | In **Stage 0**, the element acts as a fix condition, suitable for the first gravity analysis. It stores the reactions and automatically converts them into applied boundary forces when switching from **Stage 0** to **Stage 1**.
   | In **Stage 1**, the is converted into the real absorbing elements, and the reactions of the previous constraint element are applied as external forces.
   | The conversion from **Stage 0** to **Stage 1** can be done with the **setParameter** command (See Example)

.. warning::

   * The boundary elements should be an extrusion of the sides of the main model along their outward normal vector.
   * The vertical sides of the main model should have an outward normal vector that points either along the global (positive or negative) X direction or along the global (positive or negative) Y vector.
   * The bottom side of the main model should have an outward normal vector that points in the negative global Z direction.
   * In 3D models the sides L (left),R (right),F (front) and K (back) may have some natural distortion due to the topography. This is supported by the boundary element, but when the distortion along the Z direction is too large, the results can slightly deteriorate.
   
   .. figure:: /_static/ASDAbsorbingBoundary/ASDAbsorbingBoundary_distortion.png
      :align: center
      :figclass: align-center
      
      Exploded-view: Effects of Z-distortion in 3D problems.

Example
^^^^^^^

| This is a small 2D example of a rectangular soil domain. The base input is a Ricker Wavelet.
| With these boundary elements you should be able to **1) enforce the free-field solution** on the soil domain and **2) absorb outgoing waves** generated when the primary wave hits the free-surface.
| This is the expected output: The blue line is the acceleration recorded at the base of the model. Point **A** and **B** represent respectively the wave entering the domain and the same wave exiting the domain after being reflected
  by the free surface. Their peak value should be exactly 1g. The purple line is the acceleration recorded at the top of the model (on the free surface). Point **C** represents the wave hitting the free-surface. Its peak value should be exactly 2g.

.. figure:: /_static/ASDAbsorbingBoundary/ASDAbsorbingBoundary_result.png
   :align: center
   :figclass: align-center

Code Developed by: **Massimo Petracca** at ASDEA Software, Italy.

.. [Nielsen2006] | Nielsen, Andreas H. "Absorbing boundary conditions for seismic analysis in ABAQUS." ABAQUS users’ conference. 2006.. (`Link to article <https://www.researchgate.net/profile/Sahand-Jabini-Asli-2/post/How_can_i_define_Absorbing_boundary_in_ABAQUS_EXPLICIT2/attachment/59d634b679197b80779925d8/AS%3A380916271730688%401467828924106/download/architecture_absorbing_auc06_babtie.pdf>`__)
