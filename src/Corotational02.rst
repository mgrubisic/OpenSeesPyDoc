.. include:: sub.txt

==============================
Corotational02 Transformation
==============================

.. _CorotTR02:

The ``Corotational02`` coordinate transformation allows small-strain frame elements to be employed in a large-deformation analysis [PerezFilippou2024]_ [DeSouza2000]_. In `Xara <https://xara.dev/>`_ and recent official OpenSees documentation, ``Corotational02`` supersedes the legacy :doc:`corotational` transformation.

.. note::

   ``Corotational02`` is available in **Xara** (``xara.Model.geomTransf("Corotational02", ...)``) and OpenSeesRT-based builds. In **OpenSees-GRIT** and standard OpenSeesPy builds, use :doc:`CorotationalBattini` for the recommended 3D corotational transformation with an orthonormal, node-order-independent frame and exact consistent tangent.

.. function:: geomTransf('Corotational02', transfTag, <*vecxz>, <'-jntOffset', *dI, *dJ>)
   :noindex:

   ========================================   ===========================================================================
   ``transfTag`` |int|                        integer tag identifying the transformation
   ``vecxz`` |listf|                          X, Y, and Z components of ``vecxz``, the vector used to define the local x-z plane of the local-coordinate system (required in 3D). The local y-axis is the cross product of ``vecxz`` and the local x-axis.
   ``dI`` |listf|                             joint offset values specified in the global coordinate system for element-end node *i* (optional; 2 values in 2D, 3 values in 3D)
   ``dJ`` |listf|                             joint offset values specified in the global coordinate system for element-end node *j* (optional; 2 values in 2D, 3 values in 3D)
   ========================================   ===========================================================================

Tcl syntax:

.. code-block:: tcl

   geomTransf Corotational02 $tag <$vecxzX $vecxzY $vecxzZ> <-jntOffset $dXi $dYi $dZi $dXj $dYj $dZj>

Xara Python syntax:

.. code-block:: python

   import xara
   model = xara.Model(ndm=3, ndf=6)
   model.geomTransf("Corotational02", tag, (vecxzX, vecxzY, vecxzZ))

.. note::

   The element coordinate system and joint offsets follow the same conventions documented for :doc:`LinearTransf`.

Example
-------

.. figure:: /_static/Corotational02/vecxz-veux.png
   :align: center
   :width: 40%
   :figclass: align-center

   A portal frame with :math:`X_3` vertical (adapted from official OpenSees / Xara documentation).

.. code-block:: python

   import xara

   model = xara.Model(ndm=3, ndf=6)
   model.node(1, (0.0, 0.0, 0.0))
   model.node(2, (width, 0.0, 0.0))
   model.node(3, (width, 0.0, height))
   model.node(4, (0.0, 0.0, height))

   model.geomTransf("Corotational02", 1, (1, 0, 0))   # Column (bending out of plane)
   model.geomTransf("Corotational02", 2, (0, 0, 1))   # Girder
   model.geomTransf("Corotational02", 3, (0, -1, 0))  # Column (bending in plane)

Theory
------

.. figure:: /_static/Corotational02/directors.png
   :align: center
   :figclass: align-center

   Corotational transformation of a two-node frame element.

Under a corotational transformation, an element's state determination is performed in a transformed configuration space represented by director fields :math:`\{\bar{\mathbf{d}}_k\}` and :math:`\{\bar{\mathbf{D}}_k\}`:

.. math::

   \left.\begin{aligned}
   \mathbf{d}_k &\triangleq \boldsymbol{\Lambda}\mathbf{D}_k \\
   \bar{\mathbf{d}}_k &\triangleq \boldsymbol{R}\mathbf{D}_k \\
   \bar{\mathbf{D}}_k &\triangleq \bar{\boldsymbol{\Lambda}}\mathbf{D}_k \\
   \end{aligned}\right.,
   \quad\text{ implying }\qquad
   \begin{aligned}
   \boldsymbol{\Lambda} &= \mathbf{d}_k\otimes\mathbf{D}_k \\
   \boldsymbol{R}       &= \bar{\mathbf{d}}_k\otimes\mathbf{D}_k \\
   \bar{\boldsymbol{\Lambda}} &= \bar{\mathbf{D}}_k\otimes\mathbf{D}_k \\
   \end{aligned}

References
----------

.. [PerezFilippou2024] Perez, C. M., and Filippou, F. C. (2024). "On Nonlinear Geometric Transformations of Finite Elements." *International Journal for Numerical Methods in Engineering*, 125(17), e7506. https://doi.org/10.1002/nme.7506
.. [DeSouza2000] De Souza, R. M. (2000). "Force-based finite element for large displacement inelastic analysis of frames." University of California, Berkeley.

.. seealso::

   :doc:`CorotationalBattini`, :doc:`corotational`, :doc:`Spherical`, :doc:`LinearTransf`
