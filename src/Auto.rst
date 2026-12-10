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
   #. Because ``Auto`` handles all multi-point constraints via ``PenaltyMP_FE``, it safely supports **chained multi-point constraints** (``equalDOF`` / ``rigidLink`` chains) independent of node numbering order, avoiding the silent mass-loss pitfall of :doc:`TransformationMethod` (Issue `#1443 <https://github.com/OpenSees/OpenSees/issues/1443>`__). On soft 1D spring models, raising ``oom`` (e.g. ``ops.constraints('Auto', '-autoPenalty', 6.0)``) further eliminates penalty flexibility.

.. warning::

   **Using ``Auto`` with :doc:`eigen`:**

   #. Always call ``ops.constraints('Auto', ...)`` **after** ``ops.wipeAnalysis()`` and **before** ``ops.eigen(numModes)``; otherwise ``eigen()`` silently falls back to ``Transformation``.
   #. **Never** combine ``constraints('Auto')`` (or ``Penalty``) with ``ops.eigen('-fullGenLapack', ...)`` or ``'-symmBandLapack'``. Because ``PenaltyMP_FE::getTangent()`` ignores the ``EigenIntegrator`` mass flag and adds :math:`\alpha \mathbf{C}^T\mathbf{C}` to both :math:`\mathbf{K}` and :math:`\mathbf{M}`, ``-fullGenLapack`` returns spurious penalty modes at :math:`\lambda \approx 1.0` (:math:`T = 2\pi \approx 6.2832\text{ s}`, one per MP constraint) ahead of the real structural modes. Always use the default eigensolver ``ops.eigen(numModes)`` (``-genBandArpack``) with ``Auto``.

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
