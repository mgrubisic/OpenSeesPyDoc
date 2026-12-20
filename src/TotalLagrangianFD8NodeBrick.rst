.. include:: sub.txt

======================================
TotalLagrangianFD8NodeBrick Element
======================================

This command constructs an eight-node Total Lagrangian finite-deformation 3D hexahedral brick element. It supports arbitrarily large 3D displacements and rotations with exact geometric stiffness and works with any standard OpenSees 3D ``nDMaterial`` (mapping Green-Lagrange strain :math:`\mathbf{E}` to 2nd Piola-Kirchhoff stress :math:`\mathbf{S}`).

.. function:: element('TotalLagrangianFD8NodeBrick', eleTag, *eleNodes, matTag, <b1, b2, b3>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  list of eight element node tags (standard OpenSees 8-node brick ordering)
   ``matTag`` |int|                      tag of a previously defined 3D ``nDMaterial``
   ``b1``, ``b2``, ``b3`` |float|        optional reference body forces in global x, y, z directions (default ``0.0``)
   ===================================   ===========================================================================

Formulation
-----------

At each of the :math:`2 \times 2 \times 2` Gauss-Legendre integration points in the undeformed reference configuration :math:`\Omega_0`:

* Deformation gradient: :math:`\mathbf{F} = \mathbf{I} + \nabla_{\mathbf{X}} \mathbf{u}`
* Green-Lagrange strain: :math:`\mathbf{E} = \tfrac{1}{2}(\mathbf{F}^T\mathbf{F} - \mathbf{I})`, passed to the 3D ``nDMaterial`` in Voigt order :math:`[E_{11}, E_{22}, E_{33}, 2E_{12}, 2E_{23}, 2E_{13}]^T`
* Consistent tangent stiffness: :math:`\mathbf{K}_T = \int_{\Omega_0} \mathbf{B}_L^T \mathbb{C} \mathbf{B}_L \, dV_0 + \int_{\Omega_0} (\nabla_{\mathbf{X}} \mathbf{N})^T \mathbf{S} (\nabla_{\mathbf{X}} \mathbf{N}) \otimes \mathbf{I}_3 \, dV_0`

With ``ElasticIsotropic``, the constitutive response corresponds to the exact Saint Venant-Kirchhoff hyperelastic solid and produces zero stress under arbitrary 3D finite rigid-body rotations.

.. note::

   #. Also available under the alias ``TotalLagrangianFD8nbrick``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 3)``.
   #. Valid ``eleResponse`` queries: ``'forces'``, ``'stiffness'``, ``'stresses'`` (2nd Piola-Kirchhoff), ``'strains'`` (Green-Lagrange), and ``'material', ip, ...``.
   #. Implements full ``sendSelf`` / ``recvSelf`` serialization (``ELE_TAG_TotalLagrangianFD8NodeBrick``).

.. seealso::

   :doc:`TotalLagrangianFD20NodeBrick`, :doc:`Brick02`, :doc:`stdBrick`
