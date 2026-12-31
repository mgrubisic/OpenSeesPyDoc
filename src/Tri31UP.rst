.. include:: sub.txt

=================
 Tri31UP Element
=================

.. function:: element('Tri31UP', eleTag, *eleNodes, matTag, thick, fBulk, fDen, k1, k2, void, alpha, <b1, b2>, <'-lumped'>)
   :noindex:

   This command is used to construct a three-node triangle with one integration point and a stabilized u-p formulation for fluid-saturated porous media in plane strain. It needs ``-ndm 2 -ndf 3``.

   ==================================   ====================================================================================================
   ``eleTag`` |int|                     unique element object tag
   ``eleNodes`` |listi|                 a list of three different nodes, in either orientation; the area must not be zero
   ``matTag`` |int|                     tag of an nDMaterial for plane strain
   ``thick`` |float|                    thickness (> 0)
   ``fBulk`` |float|                    bulk modulus of the pore fluid (> 0)
   ``fDen`` |float|                     mass density of the pore fluid
   ``k1`` ``k2`` |float|                permeability in the global x- and y-directions
   ``void`` |float|                     void ratio :math:`e`
   ``alpha`` |float|                    stabilization parameter of the pressure, see below; ``0`` for none
   ``b1`` ``b2`` |float|                body accelerations in the global x- and y-directions (optional, both, default ``0``)
   ``'-lumped'`` |str|                  lump the mass of the displacements (optional)
   ==================================   ====================================================================================================

.. important::

   The element is in the ``openseespy-grit`` wheels of version 3.8.7.1. The page follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/model/elements/Tri31UP.html>`__; the input, the responses and the example were checked with that version.

.. figure:: /_static/Tri31UP/Tri31UP.png
   :align: center
   :width: 60%
   :alt: Three-node triangle with a pore pressure at each node

   Numbering of the nodes; the blue circles mark the nodes with pore pressure

Pore pressure
^^^^^^^^^^^^^

DOFs 1 to 2 are the displacements of the solid. DOF 3 belongs to the pore pressure :math:`p`:

* its velocity is the pore pressure, so ``nodeVel(nodeTag, 3)`` returns :math:`p`;
* its acceleration is the rate of the pressure, and its displacement is the time integral of the pressure.

Fix DOF 3 for a drained boundary with zero pressure.

Formulation
^^^^^^^^^^^

The solid has one material point and constant strain. The pressure is stabilized by the matrix

.. math::

   T_{ij} = \alpha t A \, \nabla N_i \cdot \nabla N_j

which acts on the rate of the pressure and adds artificial compressibility. The storage coefficient is :math:`n/K_f`, with the bulk modulus of the fluid :math:`K_f` and the porosity :math:`n = e/(1 + e)`. The coefficient :math:`\alpha` has the units of length squared divided by stress and is not the Biot coefficient. The estimate :math:`\alpha = h^2/[4(K_s + 4G_s/3)]`, with the element size :math:`h` and the bulk and shear moduli :math:`K_s, G_s` of the solid phase, comes from the quadrilateral element :doc:`SSPquadUP` and has **not** been calibrated for this element. Check the effect of ``alpha``, the mesh and the time step.

.. warning::

   The element is experimental. A linear triangle can lock in bending and in drained, nearly incompressible conditions; the stabilization of the pressure does not remove this and does not guarantee a monotonic pressure field.

.. note::

   #. Use a transient integrator, such as ``Newmark``. The pressure equations are in the generalized mass and damping matrices, so a static analysis does not contain them.
   #. The generalized mass matrix is indefinite. Use a general solver, such as ``BandGeneral``, ``UmfPack`` or ``FullGeneral``.
   #. The material gives the effective stresses and the mass density of the mixture (saturated soil). ``fDen`` is used in the gravity term of the fluid.
   #. The body forces are accelerations (components of the gravity vector), not unit weights.
   #. The permeabilities are the coefficients in :math:`\boldsymbol{q} = \boldsymbol{k}(-\nabla p + \rho_f \boldsymbol{b})`. Divide the hydraulic conductivity by the unit weight of the fluid.
   #. Rayleigh damping acts on the displacements only. Boundary tractions and fluxes must be given as nodal loads.
   #. The order of the arguments differs from that of :doc:`tri31`, and the edge pressures of :doc:`SSPquadUP` are not available.
   #. Responses: ``'force'`` (9 values, without inertia), ``'dynamicForce'`` (with inertia and damping), ``'stress'`` and ``'strain'`` (3 values: xx, yy, xy, with the engineering shear strain), ``'mass'``, ``'damping'``, ``'stiffness'``, ``'initialStiffness'`` and ``'material', 1, ...``.
   #. The parameters ``xPerm``, ``yPerm`` and ``alpha`` can be updated during the analysis; other parameters are passed to the material.

Example
^^^^^^^

One element under its own weight, with a drained node at the top. The example checks the installation; it is not a validation.

.. literalinclude:: /_static/Tri31UP/tri31up.py
   :language: python

Output::

   completed: True
   pore pressure [4.47, 6.589, 0.0]
   settlement of the top 1.969e-04

.. seealso::

   :doc:`SSPquadUP`, :doc:`tri31`, :doc:`SSPtetUP`, and the official `comparison of u-p elements for a soil column <https://opensees.github.io/OpenSeesDocumentation/user/examples/UWExamples/freeField2D_UPcomparison/index.html>`__

Code developed by: Pedro Arduino (University of Washington).

**References**

* McGann, C.R., Arduino, P. and Mackenzie-Helnwein, P. (2012). Stabilized single-point 4-node quadrilateral element for dynamic analysis of fluid saturated porous media. *Acta Geotechnica*, 7(4), 297-311. (Quadrilateral element; it does not validate the triangle.)
