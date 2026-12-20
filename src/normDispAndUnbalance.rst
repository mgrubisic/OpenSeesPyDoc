.. include:: sub.txt

======================
 NormDispAndUnbalance
======================

.. function:: test('NormDispAndUnbalance',tolIncr,tolR,iter,pFlag=0,nType=2,maxincr=-1)
   :noindex:

   Create a ``NormDispAndUnbalance`` test, which checks if **both**
   ``'NormDispIncr'`` and ``'NormUnbalance'`` have converged.

   ======================   =============================================================
   ``tolIncr`` |float|      Tolerance for displacement increment norm (:math:`\Delta \mathbf{U}`)
   ``tolR`` |float|         Tolerance for unbalanced force norm (:math:`\mathbf{R}(\mathbf{U})`)
   ``iter`` |int|           Max number of iterations to check
   ``pFlag`` |int|          Print flag (optional, default = ``0``):

                            * 0 print nothing.
                            * 1 print information on norms each time ``test()`` is invoked.
                            * 2 print information on norms and number of iterations at end of successful test.
                            * 4 at each step it will print the norms and also the :math:`\Delta U` and :math:`R(U)` vectors.
                            * 5 if it fails to converge at end of ``iter`` it will print an error message **but return a successful test**.

   ``nType`` |int|          Type of norm: ``0`` = max-norm, ``1`` = 1-norm, ``2`` = 2-norm (optional, default = ``2``).
   ``maxincr`` |int|        Maximum number of norm increases before aborting (optional, default = ``-1``, disabled).
   ======================   =============================================================

.. note::

   In ``mgrubisic/OpenSees-Master``, ``NormDispAndUnbalance`` accepts 3, 4, 5, or 6 arguments cleanly (fixing the upstream parser bug that required 4 arguments and overwrote ``iter``/``pFlag`` when 6 arguments were supplied) and is registered in ``FEM_ObjectBrokerAllClasses`` for ``OpenSeesMP`` and ``save``/``restore``.
