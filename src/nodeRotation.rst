.. include:: sub.txt

====================
nodeRotation command
====================

.. _nodeRotation:

.. note::

   **Xara feature.** ``nodeRotation`` is available in `Xara <https://xara.dev/>`_ (``model.nodeRotation(tag)`` / Tcl ``nodeRotation tag``). In standard OpenSeesPy builds, nodal rotational DOFs are queried via :doc:`nodeDisp`.

.. function:: nodeRotation(nodeTag)

   Return the current finite rotation at a node as a normalized unit quaternion ``[qx, qy, qz, qw]`` (with the scalar part ``qw`` stored last).

   ========================   =============================================================
   ``nodeTag`` |int|          tag of the node from which to obtain the rotation
   ========================   =============================================================

Why Quaternions Are Needed for Large 3D Rotations
-------------------------------------------------

In small-deformation analysis, nodal rotations are obtained with :doc:`nodeDisp`. Under large 3D finite rotations, however, algebraic sums of incremental rotation vectors returned by ``nodeDisp`` do not compose correctly on :math:`SO(3)`. ``nodeRotation`` returns the exact normalized quaternion representation of the current nodal orientation.

References
----------

* Perez, C. M., and Filippou, F. C. (2024). "On nonlinear geometric transformations of finite elements." *International Journal for Numerical Methods in Engineering*, 125(17), e7506. https://doi.org/10.1002/nme.7506

.. seealso::

   :doc:`nodeDisp`, :doc:`ExactFrame3d`, :doc:`CorotationalBattini`, :doc:`Spherical`
