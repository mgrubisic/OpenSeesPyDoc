.. include:: sub.txt

====================
nodeRotation command
====================

.. _nodeRotation:

.. important::

   **OpenSees-GRIT extension (after v3.8.7.1) & Xara.** ``nodeRotation`` is available in both the Python (``ops.nodeRotation(nodeTag)``) and Tcl (``nodeRotation nodeTag``) interpreters on the OpenSees-GRIT development ``master`` branch (ported from Xara); it is not yet included in released public wheels. In standard upstream OpenSeesPy builds, nodal rotational DOFs are queried via :doc:`nodeDisp`.

.. function:: nodeRotation(nodeTag)

   Return the current finite 3D rotation at a node as a normalized unit quaternion ``[qx, qy, qz, qw]`` (vector part ``[qx, qy, qz]`` first, scalar part ``qw`` last; identity rotation is ``[0.0, 0.0, 0.0, 1.0]``).

   ========================   =============================================================
   ``nodeTag`` |int|          tag of the node from which to obtain the rotation
   ========================   =============================================================

Why Quaternions Are Needed for Large 3D Rotations
-------------------------------------------------

In small-deformation analysis, nodal rotations are obtained with :doc:`nodeDisp`. Under large 3D finite rotations, however, algebraic sums of incremental rotation vectors returned by ``nodeDisp`` do not compose correctly on :math:`SO(3)`. In OpenSees-GRIT, ``Node::incrTrialDisp()`` composes spatial rotation increments directly on :math:`SO(3)` via unit quaternions (:math:`q_{n+1} = \exp(\Delta\boldsymbol{\theta}) \otimes q_n`), and ``commitState()``, ``revertToLastCommit()``, and ``revertToStart()`` maintain the exact committed and trial orientations. ``nodeRotation`` returns this normalized quaternion representation of the current trial nodal orientation.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)
   ops.node(1, 0.0, 0.0, 0.0)
   ops.node(2, 1.0, 0.0, 0.0)
   # ... run 3D geometrically nonlinear analysis ...
   qx, qy, qz, qw = ops.nodeRotation(2)

References
----------

* Perez, C. M., and Filippou, F. C. (2024). "On nonlinear geometric transformations of finite elements." *International Journal for Numerical Methods in Engineering*, 125(17), e7506. https://doi.org/10.1002/nme.7506

.. seealso::

   :doc:`nodeDisp`, :doc:`ExactFrame3d`, :doc:`CorotationalBattini`, :doc:`Spherical`
