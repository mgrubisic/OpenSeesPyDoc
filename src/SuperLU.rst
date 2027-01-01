.. include:: sub.txt

=============
 SuperLU SOE
=============

.. function:: system('SuperLU', <'-permSpec', permSpec>, <'-symm'>)
   :noindex:

   This command is used to construct a SparseGEN linear system of equation object. As the name implies, this class is used for sparse matrix systems. The solution of the sparse matrix is carried out using `SuperLU`_.

   ================================   =============================================================
   ``'-permSpec', permSpec`` |int|    Column permutation strategy passed to SuperLU (optional; default ``3``):

                                      * ``0`` — natural ordering
                                      * ``1`` — minimum degree ordering on :math:`A^T A`
                                      * ``2`` — minimum degree ordering on :math:`A^T + A`
                                      * ``3`` — approximate minimum degree (COLAMD) for unsymmetric matrices
   ``'-symm'`` |str|                  Optional flag enabling symmetric-mode pivoting in SuperLU (reduces fill-in for structurally symmetric matrices).
   ================================   =============================================================
