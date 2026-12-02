.. include:: sub.txt

=========================
 Auto Constraint Handler
=========================

.. function:: constraints('Auto', '-verbose', '-autoPenalty', oom, '-userPenalty', userPenalty)
   :noindex:

   =======================   ===========================================================================================================================================================================================================================================================================================
   ``-verbose`` |str|        print information about the penalty values used (optional)
   ``oom`` |float|           with **-autoPenalty**, each multi-point constraint is given an automatic penalty value :math:`\alpha_M = 10^{koom + oom}`, where :math:`koom = round(\log_{10}(K))` is the approximate order of magnitude of the (initial) stiffness at the nodes of the constraint (optional: default = 3)
   ``userPenalty`` |float|   with **-userPenalty**, the same penalty value :math:`\alpha_M` is used for all multi-point constraints (optional)
   =======================   ===========================================================================================================================================================================================================================================================================================

Discussion
^^^^^^^^^^

This command is used to construct an Auto constraint handler, which combines the advantages of the :doc:`TransformationMethod` and :doc:`PenaltyMethod` methods: single-point constraints are handled with the transformation method, and multi-point constraints with the penalty method. By default the penalty value of each multi-point constraint is chosen automatically, from the stiffness at the nodes it connects.

.. note::

   #. **-autoPenalty** (the default) and **-userPenalty** cannot both be given.
   #. With the automatic penalty values, the penalty factor does not have to be chosen by hand, and is scaled to the stiffness of each part of the model.

Example
^^^^^^^

The following example creates an Auto constraint handler with the default settings, i.e. automatic penalty values for each multi-point constraint.

.. code-block:: python

   ops.constraints('Auto')

Example
^^^^^^^

The following example creates an Auto constraint handler that prints information (**-verbose**) and uses penalty values **4** orders of magnitude larger than the stiffness at the nodes of each multi-point constraint.

.. code-block:: python

   ops.constraints('Auto', '-verbose', '-autoPenalty', 4)

Code Developed by: **Massimo Petracca** at ASDEA Software, Italy.
