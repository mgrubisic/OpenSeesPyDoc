.. include:: sub.txt

==============================
 TenNodeTetrahedronUP Element
==============================

.. function:: element('TenNodeTetrahedronUP', eleTag, *eleNodes, matTag, bulk, fDen, k1, k2, k3, <b1, b2, b3>)
   :noindex:

   This command is used to construct a tetrahedron with quadratic displacements at ten nodes and linear pore pressure at the four corners, for fluid-saturated porous media. The element has 34 DOFs and four integration points.

   ==================================   ====================================================================================================
   ``eleTag`` |int|                     unique element object tag
   ``eleNodes`` |listi|                 a list of ten nodes: four corners with 4 DOFs, then six midside nodes with 3 DOFs, in the order below
   ``matTag`` |int|                     tag of an nDMaterial for three-dimensional stress states
   ``bulk`` |float|                     combined bulk modulus of the storage :math:`K_c = K_f/n` (> 0), see the warning
   ``fDen`` |float|                     mass density of the pore fluid
   ``k1`` ``k2`` ``k3`` |float|         permeability in the global x-, y- and z-directions
   ``b1`` ``b2`` ``b3`` |float|         body accelerations in the global x-, y- and z-directions (optional, default ``0``)
   ==================================   ====================================================================================================

.. important::

   The element is in the ``openseespy-grit`` wheels of version 3.8.7.1. The page follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/model/elements/TenNodeTetrahedronUP.html>`__; the input, the responses and the example were checked with that version.

.. warning::

   ``bulk`` is not the bulk modulus of the fluid. The storage coefficient of the element is :math:`1/K_c`. For a fluid with the bulk modulus :math:`K_f` and a porosity :math:`n = e/(1 + e)`, give :math:`K_c = K_f/n`. The element has no void ratio and does not make this conversion, unlike :doc:`SSPtetUP`.

Nodes
^^^^^

Create the corners with ``-ndm 3 -ndf 4`` and then the midside nodes with ``-ndm 3 -ndf 3``. The element checks the number of DOFs of each node.

   ==============   =====   =====   =====   =====   =====   =====
   Midside node     5       6       7       8       9       10
   ==============   =====   =====   =====   =====   =====   =====
   Edge (corners)   1-2     2-3     3-1     1-4     3-4     2-4
   ==============   =====   =====   =====   =====   =====   =====

.. figure:: /_static/TenNodeTetrahedronUP/TenNodeTetrahedronUP.png
   :align: center
   :width: 60%
   :alt: Ten-node tetrahedron with a pore pressure at the four corners

   Numbering of the nodes; the blue circles mark the nodes with pore pressure

Pore pressure
^^^^^^^^^^^^^

DOFs 1 to 3 of the corner nodes are the displacements of the solid. DOF 4 belongs to the pore pressure :math:`p`:

* its velocity is the pore pressure, so ``nodeVel(nodeTag, 4)`` returns :math:`p`;
* its acceleration is the rate of the pressure, and its displacement is the time integral of the pressure.

Fix DOF 4 for a drained boundary with zero pressure.

The midside nodes have no pore pressure. The element has no stabilization parameter and no ``'-lumped'`` option.

.. note::

   #. Use a transient integrator, such as ``Newmark``. The pressure equations are in the generalized mass and damping matrices, so a static analysis does not contain them.
   #. The generalized mass matrix is indefinite. Use a general solver, such as ``BandGeneral``, ``UmfPack`` or ``FullGeneral``.
   #. The material gives the effective stresses and the mass density of the mixture (saturated soil). ``fDen`` is used in the gravity term of the fluid.
   #. The body forces are accelerations (components of the gravity vector), not unit weights.
   #. The permeabilities are the coefficients in :math:`\boldsymbol{q} = \boldsymbol{k}(-\nabla p + \rho_f \boldsymbol{b})`. Divide the hydraulic conductivity by the unit weight of the fluid.
   #. Rayleigh damping acts on the displacements only. Boundary tractions and fluxes must be given as nodal loads.
   #. Responses: ``'force'`` (34 values, without inertia), ``'forceIncInertia'``, ``'stress'`` and ``'strain'`` (24 values, six for each integration point: xx, yy, zz, xy, yz, xz, with engineering shear strains), ``'pressure'`` (at the four corners), ``'mass'``, ``'damping'``, ``'stiffness'`` and ``'material', matNum, ...`` with ``matNum`` from 1 to 4.
   #. The parameters ``xPerm``, ``yPerm`` and ``zPerm`` can be updated during the analysis; other parameters are passed to the material.

Example
^^^^^^^

One element under its own weight, with a drained node at the top. The example checks the installation; it is not a validation.

.. literalinclude:: /_static/TenNodeTetrahedronUP/tentetup.py
   :language: python

Output::

   completed: True
   pore pressure [13.273, -1.021, -1.021, 0.0]
   settlement of the top 3.700e-04

.. seealso::

   :doc:`TenNodeTetrahedron`, :doc:`SSPtetUP`, :doc:`brickUP`, and the official `comparison of u-p elements for a soil column <https://opensees.github.io/OpenSeesDocumentation/user/examples/UWExamples/freeField3D_UPcomparison/index.html>`__

Code developed by: Marlio Molina Manrique (Politecnico di Torino) and Pedro Arduino (University of Washington).
