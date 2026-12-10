.. include:: sub.txt

===================
 partition command
===================

.. function:: partition('-ncuts', ncuts, '-niter', niters, '-ufactor', ufactor, '-info')

   In a parallel environment, this command partitions the model. It requires that all processors
   have the exact same model to be partitioned. 

   ========================   ===========================================================================
   ``ncuts`` |int|            Specifies the number of different partitionings that it will compute. 
                              The final partitioning is the one
                              that achieves the best edge cut or communication volume. 
                              (Optional default is 1).
   ``niters`` |int|           Specifies the number of iterations for the refinement algorithms 
                              at each stage of the uncoarsening process. 
                              (Optional default is 10).
   ``ufactor`` |int|          Specifies the maximum allowed load imbalance among the partitions. 
                              (Optional default is 30, indicating a load imbalance of 1.03).
   ``'-info'`` |str|          print information. (optional)
   ========================   ===========================================================================

.. note::

   #. Call ``ops.partition()`` **once**, after building the identical model (nodes, materials, sections, elements, masses, restraints, and constraints) on all MPI ranks and **before** creating recorders, linear systems, numberers, or analyses.
   #. In ``mgrubisic/OpenSees-Master`` (upstream PR `#1878 <https://github.com/OpenSees/OpenSees/pull/1878>`__), ``'-ufactor'`` parsing was fixed to assign the METIS imbalance tolerance properly and a compile-time ``static_assert`` verifies 32-bit METIS ``idx_t`` compatibility with ``MPI_INT``.

Example
^^^^^^^

.. code-block:: python

   if ops.getNP() > 1:
       ops.partition('-ufactor', 30)



