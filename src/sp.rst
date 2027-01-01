.. include:: sub.txt

============
 sp command
============

.. function:: sp(nodeTag, dof, dofValue, <'-subtractInit'>)

   This command is used to construct a single-point constraint object and add it to the enclosing LoadPattern.

   ==========================   =============================================================
   ``nodeTag`` |int|            tag of node to which constraint is applied.
   ``dof`` |int|                the degree-of-freedom at the node to which constraint
                                is applied (1 through ndf)
   ``dofValue`` |float|         reference constraint value.
   ``'-subtractInit'`` |str|    optional flag to subtract the node's initial displacement at the start of the load pattern so the imposed motion is incremental (PR `#1570` / OpenSees 3.7.1+)
   ==========================   =============================================================


.. note::

   #. The ``dofValue`` is a reference value; the time series provides the load factor, and their product is the constraint actually applied to the node.
   #. In Tcl / Xara, additional optional flags ``-const`` (constant constraint) and ``-pattern $patternTag`` (explicit target pattern) are also accepted.
