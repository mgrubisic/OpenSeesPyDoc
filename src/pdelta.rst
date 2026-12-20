.. include:: sub.txt

=======================
 PDelta Transformation
=======================

.. function:: geomTransf('PDelta', transfTag, <'-jntOffset', *dI, *dJ>, <'-consistent'>)
   :noindex:

.. function:: geomTransf('PDelta', transfTag, *vecxz, <'-jntOffset', *dI, *dJ>, <'-consistent'>)
   :noindex:

   This command is used to construct the P-Delta Coordinate Transformation (PDeltaCrdTransf) object, which performs a linear geometric transformation of beam stiffness and resisting force from the basic system to the global coordinate system, considering second-order P-Delta effects.



   ================================   ===========================================================================
   ``transfTag`` |int|                integer tag identifying transformation
   ``vecxz`` |listf|                  X, Y, and Z components of vecxz, the vector used
                                      to define the local x-z plane of the local-coordinate
                                      system. The local y-axis is defined by taking the
                                      cross product of the vecxz vector and the x-axis.
                                      These components are specified in the global-coordinate
                                      system X,Y,Z and define a vector that is in a plane
                                      parallel to the x-z plane of the local-coordinate
                                      system. These items need to be specified for the
                                      three-dimensional problem.
   ``dI`` |listf|                     joint offset values: offsets specified with respect
                                      to the global coordinate system for element-end
                                      node i (the number of arguments depends on the
                                      dimensions of the current model). Optional.
   ``dJ`` |listf|                     joint offset values: offsets specified with respect
                                      to the global coordinate system for element-end
                                      node j (the number of arguments depends on the
                                      dimensions of the current model). Optional.
   ``'-consistent'`` |str|            optional flag (2D and 3D): include the axial-force
                                      variation term :math:`(\Delta / L)\,\partial N / \partial \mathbf{u}`
                                      in the tangent stiffness matrix so that the tangent is
                                      exact (consistent with the P-Delta resisting force).
   ================================   ===========================================================================

.. note::

   * P LARGE Delta effects do not include P small delta effects.
   * By default (without ``'-consistent'``), the tangent includes only the symmetric geometric stiffness term :math:`N / L`, omitting the derivative of the P-Delta shear with respect to the axial force. Passing ``'-consistent'`` adds :math:`(\Delta / L)\,\partial N / \partial \mathbf{u}` (in both 2D and 3D) to restore quadratic Newton convergence when axial force varies with displacement.
   * Because the consistent P-Delta tangent is **nonsymmetric**, use a nonsymmetric linear solver (such as ``BandGeneral``, ``UmfPack``, ``SparseGeneral``, ``FullGeneral``, or unsymmetric ``Mumps``) whenever ``'-consistent'`` is enabled.
   * The ``'-consistent'`` setting is preserved across ``getCopy()`` and ``sendSelf()``/``recvSelf()`` (compatible with ``OpenSeesMP`` and ``save``/``restore``).

Example
^^^^^^^

.. code-block:: python

   # 2D P-Delta with consistent tangent
   ops.geomTransf('PDelta', 1, '-consistent')

   # 3D P-Delta with rigid joint offsets and consistent tangent
   ops.geomTransf('PDelta', 2, 0.0, 0.0, 1.0,
                  '-jntOffset', 0.0, 0.0, 0.15, 0.0, 0.0, -0.15,
                  '-consistent')
