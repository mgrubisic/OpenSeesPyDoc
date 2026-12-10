.. include:: sub.txt

===================
 Parallel Commands
===================

The parallel commands are currently only
working in the Linux version.
The parallel OpenSeesPy is similar to OpenSeesMP, which
requires users to divide the model
to distributed processors.

You can still run the single-processor version as before.
To run the parallel version, you have
to install a MPI implementation, such as `mpich`_. Then
call your python scripts in the command line

::

  mpiexec -np np python filename.py


where ``np`` is the number of processors to be used,
``python`` is the python interpreter, and
``filename.py`` is the script name.

Inside the script, OpenSeesPy is still imported as

::

  import openseespy.opensees as ops

Common problems and parallel best practices:

#. Unmatched ``send`` / ``recv`` will cause deadlock.
#. Writing to the same files at the same time from different processors will cause race conditions: guard directory creation, logging, and summary output with ``if ops.getPID() == 0:``, and give every rank a unique :doc:`MPCORecorder` file (e.g. ``model.part-<pid>.mpco``) with the ``'-sync'`` flag.
#. Poor model decomposition will cause load imbalance: tune :doc:`partition` with ``'-ufactor'`` if needed.
#. For implicit analyses use :doc:`Mumps` with :doc:`ParallelRCMNumberer` (and hybrid MPI × OpenMP); for explicit dynamic analyses use :doc:`MPIDiagonal` with :doc:`ExplicitBathe` or :doc:`explicitDifference` in pure-MPI mode (``OMP_NUM_THREADS=1``).
#. For static displacement control in OpenSeesPy-MP (``_PARALLEL_INTERPRETERS``), always use :doc:`ParallelDisplacementControl` (not ``DistributedDisplacementControl``).
#. In ``mgrubisic/OpenSees-Master`` (upstream PR `#1879 <https://github.com/OpenSees/OpenSees/pull/1879>`__), ``MPI_MachineBroker`` guards ``MPI_Finalized()`` so Python scripts combining ``openseespy.opensees`` with ``mpi4py`` exit cleanly without aborting.
#. On shared partition-boundary nodes, average kinematic results (``nodeDisp``, ``nodeVel``, ``nodeAccel``) and sum force/reaction results (``nodeReaction``) across owning ranks — handled automatically by the :doc:`opensees_stko` toolkit.


Following are commands and guides related to parallel computing:

#. :doc:`getPID`
#. :doc:`getNP`
#. :doc:`barrier`
#. :doc:`send`
#. :doc:`recv`
#. :doc:`Bcast`
#. :doc:`setStartNodeTag`
#. :doc:`domainChange`
#. :doc:`ParallelPlainNumberer`
#. :doc:`ParallelRCMNumberer`
#. :doc:`Mumps`
#. :doc:`MPIDiagonal`
#. :doc:`ParallelDisplacementControl`
#. :doc:`partition`
#. :doc:`MPCORecorder`
#. :doc:`compilehpc`
#. :doc:`opensees_stko`



.. toctree::
   :maxdepth: 1
   :hidden:

   getPID
   getNP
   barrier
   send
   recv
   Bcast
   setStartNodeTag
   domainChange
   partition




