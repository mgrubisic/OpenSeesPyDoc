.. include:: sub.txt

==================
 SSPtetUP Element
==================

.. function:: element('SSPtetUP', eleTag, *eleNodes, matTag, fBulk, fDen, k1, k2, k3, void, alpha, <b1, b2, b3>, <'-lumped'>)
   :noindex:

   This command is used to construct a four-node tetrahedron with one integration point and a stabilized u-p formulation for fluid-saturated porous media. Displacements and pore pressure are linear. It needs ``-ndm 3 -ndf 4``.

   ==================================   ====================================================================================================
   ``eleTag`` |int|                     unique element object tag
   ``eleNodes`` |listi|                 a list of four different nodes, in either orientation; the volume must not be zero
   ``matTag`` |int|                     tag of an nDMaterial for three-dimensional stress states
   ``fBulk`` |float|                    bulk modulus of the pore fluid (> 0)
   ``fDen`` |float|                     mass density of the pore fluid
   ``k1`` ``k2`` ``k3`` |float|         permeability in the global x-, y- and z-directions
   ``void`` |float|                     void ratio :math:`e`
   ``alpha`` |float|                    stabilization parameter of the pressure, see below; ``0`` for none
   ``b1`` ``b2`` ``b3`` |float|         body accelerations in the global x-, y- and z-directions (optional, all three, default ``0``)
   ``'-lumped'`` |str|                  lump the mass of the displacements (optional)
   ==================================   ====================================================================================================

.. important::

   The element is in the ``openseespy-grit`` wheels of version 3.8.7.1. The page follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/model/elements/SSPtetUP.html>`__; the input, the responses and the example were checked with that version.

.. figure:: /_static/SSPtetUP/SSPtetUP.png
   :align: center
   :width: 60%
   :alt: Four-node tetrahedron with a pore pressure at each corner

   Numbering of the nodes; the blue circles mark the nodes with pore pressure

Pore pressure
^^^^^^^^^^^^^

DOFs 1 to 3 are the displacements of the solid. DOF 4 belongs to the pore pressure :math:`p`:

* its velocity is the pore pressure, so ``nodeVel(nodeTag, 4)`` returns :math:`p`;
* its acceleration is the rate of the pressure, and its displacement is the time integral of the pressure.

Fix DOF 4 for a drained boundary with zero pressure.

Formulation
^^^^^^^^^^^

The solid has one material point and constant strain. The pressure is stabilized by the matrix

.. math::

   T_{ij} = \alpha V \, \nabla N_i \cdot \nabla N_j

which acts on the rate of the pressure and adds artificial compressibility. The storage coefficient is :math:`n/K_f`, with the bulk modulus of the fluid :math:`K_f` and the porosity :math:`n = e/(1 + e)`. The coefficient :math:`\alpha` has the units of length squared divided by stress and is not the Biot coefficient. The estimate :math:`\alpha = \alpha_0 h^2/(K_s + 4G_s/3)`, with the element size :math:`h` and the bulk and shear moduli :math:`K_s, G_s` of the solid phase, comes from the brick element :doc:`SSPbrickUP` and has **not** been calibrated for this element. Check the effect of ``alpha``, the mesh and the time step.

.. warning::

   The element is experimental. A linear tetrahedron can lock in bending and in drained, nearly incompressible conditions; the stabilization of the pressure does not remove this and does not guarantee a monotonic pressure field.

.. note::

   #. Use a transient integrator, such as ``Newmark``. The pressure equations are in the generalized mass and damping matrices, so a static analysis does not contain them.
   #. The generalized mass matrix is indefinite. Use a general solver, such as ``BandGeneral``, ``UmfPack`` or ``FullGeneral``.
   #. The material gives the effective stresses and the mass density of the mixture (saturated soil). ``fDen`` is used in the gravity term of the fluid.
   #. The body forces are accelerations (components of the gravity vector), not unit weights.
   #. The permeabilities are the coefficients in :math:`\boldsymbol{q} = \boldsymbol{k}(-\nabla p + \rho_f \boldsymbol{b})`. Divide the hydraulic conductivity by the unit weight of the fluid.
   #. Rayleigh damping acts on the displacements only. Boundary tractions and fluxes must be given as nodal loads.
   #. Responses: ``'force'`` (16 values, without inertia), ``'stress'`` and ``'strain'`` (6 values: xx, yy, zz, xy, yz, xz, with engineering shear strains), ``'mass'``, ``'damping'``, ``'stiffness'`` and ``'material', 1, ...``.
   #. The parameters ``xPerm``, ``yPerm``, ``zPerm`` and ``alpha`` can be updated during the analysis; other parameters are passed to the material.

Example
^^^^^^^

One element under its own weight, with a drained node at the top. The example checks the installation; it is not a validation.

.. literalinclude:: /_static/SSPtetUP/ssptetup.py
   :language: python

Output::

   completed: True
   pore pressure [3.252, 4.291, 4.291, 0.0]
   settlement of the top 1.343e-04

.. seealso::

   :doc:`SSPbrickUP`, :doc:`TenNodeTetrahedronUP`, :doc:`Tri31UP`, and the official `comparison of u-p elements for a soil column <https://opensees.github.io/OpenSeesDocumentation/user/examples/UWExamples/freeField3D_UPcomparison/index.html>`__

Code developed by: Pedro Arduino (University of Washington) and Marlio Molina Manrique (Politecnico di Torino).

**References**

* McGann, C.R., Arduino, P. and Mackenzie-Helnwein, P. (2015). A stabilized single-point finite element formulation for three-dimensional dynamic analysis of saturated soils. *Computers and Geotechnics*, 66, 126-141. (Brick element; it does not validate the tetrahedron.)
