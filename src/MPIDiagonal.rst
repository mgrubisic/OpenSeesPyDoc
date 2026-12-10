.. include:: sub.txt

====================
 MPIDiagonal Solver
====================

.. function:: system('MPIDiagonal')
   :noindex:

   Constructs a distributed diagonal linear system of equations (``MPIDiagonalSOE`` / ``MPIDiagonalSolver``) for parallel explicit dynamic analysis in OpenSeesPy-MP (``_PARALLEL_INTERPRETERS``).

Discussion
^^^^^^^^^^

``MPIDiagonal`` stores only the diagonal mass matrix distributed across MPI ranks and performs zero matrix factorization. It is the preferred linear system for large-scale parallel explicit transient analyses paired with :doc:`ExplicitBathe`, :doc:`explicitDifference`, or :doc:`centralDifference`, scaling cleanly in pure-MPI mode (``OMP_NUM_THREADS=1``) across full HPC nodes and multi-node interconnects.

.. note::

   #. Use ``system('MPIDiagonal')`` with ``algorithm('Linear')`` and an explicit transient integrator (such as :doc:`ExplicitBathe` or :doc:`explicitDifference`).
   #. Mass lumping is supported for ``MPIDiagonal`` (upstream PR `#1685 <https://github.com/OpenSees/OpenSees/pull/1685>`__).
   #. For implicit static or transient analyses in parallel OpenSeesPy-MP, use :doc:`Mumps` instead.

Example
^^^^^^^

.. code-block:: python

   if ops.getNP() > 1:
       ops.partition()

   ops.constraints('Transformation')
   ops.numberer('ParallelRCM')
   ops.system('MPIDiagonal')
   ops.algorithm('Linear')
   ops.integrator('ExplicitBathe', 0.54)
   ops.analysis('Transient')
