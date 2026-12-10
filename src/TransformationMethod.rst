.. include:: sub.txt

=======================
 Transformation Method
=======================

.. function:: constraints('Transformation')
   :noindex:

   This command is used to construct a transformation constraint handler, which enforces the constraints using the transformation method. The following is the command to construct a transformation constraint handler

.. note::

   * The single-point constraints when using the transformation method are done directly. The matrix equation is not manipulated to enforce them, rather the trial displacements are set directly at the nodes at the start of each analysis step.
   * Great care must be taken when multiple constraints are being enforced as the transformation method does not follow constraints:

     #. If a node is fixed, constrain it with the fix command and not equalDOF or other type of constraint.

     #. If multiple nodes are constrained, make sure that the retained node is not constrained in any other constraint.

   And remember if a node is constrained to multiple nodes in your model it probably means you have messed up.

.. warning::

   **Chained multi-point constraints (OpenSees Issue `#1443 <https://github.com/OpenSees/OpenSees/issues/1443>`__):**
   ``TransformationConstraintHandler::doneNumberingDOF()`` resolves constrained DOF equation IDs in a **single pass** in ascending node-tag order. If multi-point constraints are chained (e.g. ``nodeA -> nodeB -> nodeC`` via ``equalDOF`` or ``rigidLink``) and ``nodeC < nodeB``, ``nodeC`` reads ``ID = -1`` before ``nodeB`` is updated and is never revisited — **silently excluding ``nodeC``'s mass and stiffness from global assembly** with no warning.

   * **Preferred fix:** connect all secondary nodes directly to a single root retained node (star topology: ``nodeA -> nodeB`` and ``nodeA -> nodeC``).
   * **When chaining is unavoidable:** use :doc:`Auto` (``ops.constraints('Auto', '-autoPenalty', 6.0)``) or :doc:`PenaltyMethod` / :doc:`LagrangeMultipliers`.
