.. include:: sub.txt

======================
HeterosisPlate Element
======================

.. _HeterosisPlate:

.. important::

   **OpenSees-GRIT extension (after v3.8.7.1).** ``HeterosisPlate`` (ported from Xara) is available on the OpenSees-GRIT development ``master`` branch in both the Python and Tcl interpreters; it is not yet included in released public wheels.

This command constructs a 9-node Mindlin-Reissner Heterosis plate bending element (Hughes & Cohen, 1978) embedded in 3D space (6 DOFs per node, 54 element DOFs).

.. function:: element('HeterosisPlate', eleTag, *eleNodes, secTag, <'-drill', drillScale>)
   :noindex:

   ==================================   ===============================================================================
   ``eleTag`` |int|                     unique element tag
   ``eleNodes`` |listi|                 list of 9 node tags ordered as 4 corner nodes (counter-clockwise),
                                        4 midside nodes, and 1 center node:
                                        ``[n1, n2, n3, n4, n5, n6, n7, n8, n9]``
   ``secTag`` |int|                     tag of a previously defined plate/shell :doc:`section`
                                        (e.g. :doc:`elasticMembranePlateSection`, :doc:`plateFiberSection`,
                                        or :doc:`LayeredShell`)
   ``'-drill', drillScale`` |float|     optional artificial drilling-DOF stabilization scale factor
                                        (alias ``'-drillScale'``; default ``1.0``)
   ==================================   ===============================================================================

Formulation
-----------

The Heterosis element eliminates both transverse shear locking and spurious zero-energy hourglass modes present in standard 8-node and 9-node Mindlin plate elements:

* **Transverse deflection (:math:`w`):** 8-node serendipity (:math:`Q_8`) interpolation (independent of the center node's transverse displacement).
* **Rotations (:math:`\theta_x, \theta_y`):** 9-node biquadratic Lagrangian (:math:`Q_9`) interpolation.
* **Selective reduced integration:** :math:`3 \times 3` Gauss-Legendre quadrature for bending stiffness and :math:`2 \times 2` Gauss-Legendre quadrature for transverse shear stiffness.

Node Numbering
--------------

The 9 nodes follow the standard quadratic quadrilateral numbering:

* Corner nodes ``n1, n2, n3, n4`` counter-clockwise at :math:`(-1,-1), (1,-1), (1,1), (-1,1)`.
* Midside nodes ``n5, n6, n7, n8`` on edges ``1-2, 2-3, 3-4, 4-1``.
* Interior center node ``n9`` at :math:`(0, 0)`.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)

   coords = [
       (0.0, 0.0), (2.0, 0.0), (2.0, 2.0), (0.0, 2.0),
       (1.0, 0.0), (2.0, 1.0), (1.0, 2.0), (0.0, 1.0),
       (1.0, 1.0),
   ]
   for nid, (x, y) in enumerate(coords, start=1):
       ops.node(nid, x, y, 0.0)

   for nid in (1, 8, 4):
       ops.fix(nid, 1, 1, 1, 1, 1, 1)

   ops.section('ElasticMembranePlateSection', 1, 30000.0, 0.25, 0.1, 0.0)
   ops.element('HeterosisPlate', 1, 1, 2, 3, 4, 5, 6, 7, 8, 9, 1)

.. note::

   #. Supports ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``ELE_TAG_HeterosisPlate``) for parallel MPI execution and :doc:`save` / :doc:`restore`.
   #. Valid :doc:`eleResponse` queries include ``'forces'`` / ``'globalForce'``, ``'stresses'``, ``'strains'``, and ``'material'`` / ``'section'``.

References
----------

* Hughes, T. J. R., and Cohen, M. (1978). "The 'Heterosis' finite element for plate bending." *Computers & Structures*, 9(5), 445–450. https://doi.org/10.1016/0045-7949(78)90041-X

.. seealso::

   :doc:`IGAShellMITC9`, :doc:`ShellMITC4`, :doc:`ShellANDeS`, :doc:`elasticMembranePlateSection`, :doc:`LayeredShell`
