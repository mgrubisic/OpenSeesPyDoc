.. include:: sub.txt

=======================================
TotalLagrangianFD20NodeBrick Element
=======================================

This command constructs a twenty-node serendipity Total Lagrangian finite-deformation 3D hexahedral brick element using :math:`3 \times 3 \times 3` Gauss-Legendre integration. It supports arbitrarily large 3D displacements and rotations with exact material and geometric tangent stiffnesses and works with any standard OpenSees 3D ``nDMaterial``.

.. function:: element('TotalLagrangianFD20NodeBrick', eleTag, *eleNodes, matTag, <b1, b2, b3>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  list of twenty element node tags (standard OpenSees :doc:`20NodeBrick` ordering: 8 corners followed by 12 mid-edge nodes)
   ``matTag`` |int|                      tag of a previously defined 3D ``nDMaterial``
   ``b1``, ``b2``, ``b3`` |float|        optional reference body forces in global x, y, z directions (default ``0.0``)
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``TotalLagrangianFD20nbrick``.
   #. Node numbering matches :doc:`20NodeBrick`: nodes 1-4 bottom corners, 5-8 top corners, 9-12 bottom mid-edges (1-2, 2-3, 3-4, 4-1), 13-16 top mid-edges (5-6, 6-7, 7-8, 8-5), 17-20 vertical mid-edges (1-5, 2-6, 3-7, 4-8).
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 3)``.
   #. Valid ``eleResponse`` queries: ``'forces'``, ``'stiffness'``, ``'stresses'`` (2nd Piola-Kirchhoff at 27 Gauss points), ``'strains'`` (Green-Lagrange at 27 Gauss points), and ``'material', ip, ...``.
   #. Implements full ``sendSelf`` / ``recvSelf`` serialization (``ELE_TAG_TotalLagrangianFD20NodeBrick``).

.. seealso::

   :doc:`TotalLagrangianFD8NodeBrick`, :doc:`20NodeBrick`, :doc:`Brick02`
