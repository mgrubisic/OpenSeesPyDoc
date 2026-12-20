.. include:: sub.txt

=============================
 Corotational Transformation
=============================

.. function:: geomTransf('Corotational', transfTag, <'-jntOffset', *dI, *dJ>)
   :noindex:

.. function:: geomTransf('Corotational', transfTag, *vecxz)
   :noindex:

   This command is used to construct the Corotational Coordinate Transformation (``CorotCrdTransf``) object. The corotational transformation can be used in large-displacement, small-strain frame analyses.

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
                                      node i (supported in 2D ``ndm=2, ndf=3`` and warping
                                      models; ignored in standard 3D ``ndm=3, ndf=6``).
   ``dJ`` |listf|                     joint offset values: offsets specified with respect
                                      to the global coordinate system for element-end
                                      node j (supported in 2D ``ndm=2, ndf=3`` and warping
                                      models; ignored in standard 3D ``ndm=3, ndf=6``).
   ================================   ===========================================================================

.. warning::

   * **Recommended 3D replacement:** For new 3D models (``ndm=3, ndf=6``) with large rotations or rigid joint offsets, use :doc:`CorotationalBattini` instead of ``'Corotational'``. Standard 3D ``CorotCrdTransf3d`` uses an approximate tangent once nodes rotate relative to each other, depends slightly on element node ordering, and **silently zeroes out** ``'-jntOffset'`` (small-rotation offsets are supported in 2D ``CorotCrdTransf2d`` only, while exact large-rotation 3D joint offsets are supported in :doc:`CorotationalBattini`).
   * The 3D tangent is nonsymmetric; use a nonsymmetric linear solver (``BandGeneral``, ``UmfPack``, ``SparseGeneral``, or unsymmetric ``Mumps``).

.. note::

   * **Automatic warping dispatch:** Depending on the active model dimensions, ``geomTransf('Corotational', ...)`` instantiates:

     * ``ndm=2, ndf=3``: ``CorotCrdTransf2d`` (supports ``'-jntOffset'``)
     * ``ndm=2, ndf=4``: ``CorotCrdTransfWarping2d`` (supports ``'-jntOffset'``)
     * ``ndm=3, ndf=6``: ``CorotCrdTransf3d`` (no joint offsets)
     * ``ndm=3, ndf=7``: ``CorotCrdTransfWarping3d`` (accepts ``*vecxz`` and ``'-jntOffset'``)

   * Currently the transformation does not transform distributed element loads (``eleLoad``) into the corotated frame.
