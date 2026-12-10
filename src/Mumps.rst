.. include:: sub.txt

==============
 MUMPS Solver
==============

.. function:: system('Mumps', '-ICNTL14', icntl14=20, '-ICNTL7', icntl7=7, '-matrixType', matType=0)
   :noindex:

   Create a system of equations using the MUMPS sparse direct solver.


   ========================   ===========================================================================
   ``icntl14`` |int|          controls the percentage increase in the estimated working space (optional, default = 20; for large 3D models increase to 80--200 if MUMPS reports workspace errors ``-8``/``-9``)
   ``icntl7`` |int|           computes a symmetric permutation (ordering) to determine the pivot order to
                              be used for the factorization in case of sequential analysis (optional, default = 7):

                              * 0: AMD
                              * 1: set by user
                              * 2: AMF
                              * 3: SCOTCH
                              * 4: PORD
                              * 5: METIS
                              * 6: AMD with QADM
                              * 7: automatic
   ``matType`` |int|          matrix symmetry type (optional, default = 0): ``0`` = unsymmetric, ``1`` = symmetric positive definite, ``2`` = general symmetric
   ========================   ===========================================================================


.. note::

   #. In ``mgrubisic/OpenSees-Master`` (upstream PR `#1877 <https://github.com/OpenSees/OpenSees/pull/1877>`__), argument parsing in ``OPS_MumpsSolver()`` was fixed so option pairs such as ``ops.system('Mumps', '-ICNTL14', 80)`` are always parsed reliably, and sequential builds construct the proper ``MumpsSOE`` object.
   #. In parallel OpenSeesPy-MP (``_PARALLEL_INTERPRETERS``), ``Mumps`` is the recommended implicit solver for static and transient analyses, typically paired with hybrid MPI + OpenMP (e.g., 16--32 MPI ranks × 4 OpenMP threads per HPC node) and :doc:`ParallelRCMNumberer`.

Example
^^^^^^^

.. code-block:: python

   ops.numberer('ParallelRCM')
   ops.system('Mumps', '-ICNTL14', 80)

.. warning::

   In parallel OpenSeesPy-MP builds, use ``Mumps`` only for domain-partitioned parallel models (after :doc:`partition`). For embarrassingly parallel parametric suites where each MPI rank runs an independent small model, use a serial solver such as :doc:`UmfPack` or :doc:`BandGen`.
