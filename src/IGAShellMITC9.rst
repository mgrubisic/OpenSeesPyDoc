.. include:: sub.txt

=====================
IGAShellMITC9 Element
=====================

This command constructs a nine-node quadratic NURBS (isogeometric) Reissner-Mindlin shell element with drilling degree of freedom, combining quadratic rational B-spline basis functions on a :math:`3 \times 3` control net with OpenSees shell section models (e.g., :doc:`elasticMembranePlateSection`, :doc:`plateFiberSection`, :doc:`LayeredShell`).

.. function:: element('IGAShellMITC9', eleTag, n1, n2, n3, n4, n5, n6, n7, n8, n9, secTag, <'-weights', w1, ..., w9>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``n1`` .. ``n9`` |int|                nine control-point node tags in :math:`3 \times 3` tensor-product order: row :math:`v=0` (``n1, n2, n3``), row :math:`v=0.5` (``n4, n5, n6``), row :math:`v=1` (``n7, n8, n9``)
   ``secTag`` |int|                      tag of a previously defined shell ``SectionForceDeformation``
   ``'-weights', w1..w9`` |float|        optional nine strictly positive NURBS control-point weights (default all ``1.0``)
   ===================================   ===========================================================================

.. note::

   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Uses quadratic Bernstein / B-spline basis functions for the open knot vector :math:`\{0, 0, 0, 1, 1, 1\}` in each parametric direction and :math:`3 \times 3` Gauss-Legendre integration.
   #. Valid ``eleResponse`` queries: ``'forces'``, ``'stiffness'``, ``'stresses'``, ``'strains'``, and ``'material', ip, ...``.
   #. Implements ``sendSelf`` / ``recvSelf`` serialization (including control-point weights) and is registered in ``FEM_ObjectBrokerAllClasses``.

.. seealso::

   :doc:`ShellMITC4`, :doc:`ShellANDeS`, :doc:`elasticMembranePlateSection`, :doc:`LayeredShell`
