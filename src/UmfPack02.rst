.. include:: sub.txt

=================================
 UmfPack02 / SparseGenCSC Solver
=================================

.. function:: system('UmfPack02', <'-det'>, <'-maxScatterBytes', bytes>)
   :noindex:

   Constructs a general nonsymmetric sparse linear system of equations in Compressed Sparse Column (CSC) format (``SparseGenCSC``) paired with the modernized UMFPACK solver (``UmfpackSolver02``), ported from `OpenSees/xara <https://github.com/OpenSees/xara>`__. Aliases ``'Umfpack02'`` and ``'SparseGenCSC'`` are also accepted.

   =========================================   ===========================================================================
   ``'-det'`` / ``'-determinant'`` |str|       optional flag: compute the matrix determinant via ``umfpack_di_get_determinant`` after each solve so that continuation integrators (such as :doc:`minUnbalDispNorm` with ``'-det'`` or ``'-detCumulative'``) can detect bifurcation and limit points
   ``'-maxScatterBytes', bytes`` |int|         optional memory budget in bytes for the hashed element-assembly scatter cache (default = ``268435456``, i.e. 256 MiB; set ``0`` to disable caching)
   =========================================   ===========================================================================

Key Features
^^^^^^^^^^^^

* **Hashed element scatter cache (``CellCache``):** Element-to-CSC scatter offsets are hashed and cached on first assembly, accelerating repeated stiffness matrix assembly in nonlinear iterative analyses.
* **Automatic numeric factorization reuse:** The UMFPACK numeric factorization is retained across consecutive right-hand-side solves and automatically invalidated whenever ``addA()`` or ``zeroA()`` modifies the system matrix.
* **Determinant computation (``-det``):** Computes the exact LU determinant for nonsymmetric systems (useful with :doc:`CorotationalBattini`, non-associated plasticity, and snap-through / snap-back continuation).
* **Sparse matrix export & serialization:** Supports :doc:`printA` with ``'-sparse'`` and ``'-binary'``, and implements ``sendSelf``/``recvSelf`` with ``FEM_ObjectBroker`` registration.

Example
^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # General nonsymmetric sparse solver with determinant tracking
   ops.system('UmfPack02', '-det')

   # Equivalent alias with custom 64 MiB scatter cache
   ops.system('SparseGenCSC', '-det', '-maxScatterBytes', 64 * 1024 * 1024)

Code Ported from: `OpenSees/xara <https://xara.dev>`__ into ``mgrubisic/OpenSees-Master``.
