.. include:: sub.txt


==============
printA command
==============

.. function:: printA(<'-file', filename>, <'-ret'>, <'-precision', nSD>, <'-sparse', baseIndex>, <'-binary'>)

   Print or return the system matrix :math:`\mathbf{A}` created by the active integrator and linear system of equations. For a static integrator, :math:`\mathbf{A}` is the tangent stiffness matrix; for a transient integrator, it is the effective dynamic matrix combining mass, damping, and stiffness. The ``printA`` command must be issued after defining the analysis (and typically after ``analyze``).

   ===================================   =====================================================================================================================================================
   ``'-file', filename`` |str|           name of file to which output is written; by default output is printed to standard error (optional)
   ``'-ret'`` |str|                      return the matrix directly to Python: a flat list of floats for dense output (``FullGeneral``), or a dictionary ``{'rowIndices', 'colIndices', 'values'}`` when combined with ``'-sparse'`` (optional)
   ``'-precision', nSD`` |int|           number of significant digits for text output, ``0 <= nSD <= 16`` (optional, default = ``6``)
   ``'-sparse', baseIndex`` |int|        output the matrix in sparse coordinate (COO) format with index base ``baseIndex`` (``0`` for 0-based indexing, ``1`` for 1-based Matrix Market format; optional, default = ``0``). Supported by sparse solvers (e.g., ``SparseGeneral``, ``UmfPack``) and ``FullGeneral``.
   ``'-binary'`` |str|                   write the sparse COO matrix to a compact native binary file instead of text. Requires ``'-file', filename`` and ``'-sparse', baseIndex``, and cannot be combined with ``'-ret'``. Returns ``0`` on success. (optional)
   ===================================   =====================================================================================================================================================

.. note::

   In the Tcl interpreter, ``printA`` also supports assembling and printing a linear combination :math:`m\mathbf{M} + c\mathbf{C} + k\mathbf{K}` directly via ``printA <-file $fileName> <-m $m> <-c $c> <-k $k>``. In Python, use the ``GimmeMCK`` integrator (:doc:`gimmeMCK`) with ``printA`` to extract individual :math:`\mathbf{M}`, :math:`\mathbf{C}`, or :math:`\mathbf{K}` matrices.

Binary Sparse Format (``-sparse ... -binary``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

When ``'-binary'`` is used with ``'-file'`` and ``'-sparse'``, ``printA`` writes the exact double-precision matrix entries in native machine byte order with no rounding:

1. Header: four 64-bit signed integers (``int64``): ``(rows, cols, nnz, baseIndex)``
2. Row indices: ``nnz`` 32-bit signed integers (``int32``)
3. Column indices: ``nnz`` 32-bit signed integers (``int32``)
4. Values: ``nnz`` 64-bit IEEE-754 floats (``double``)

Example
^^^^^^^

.. code-block:: python

   import array, struct
   import openseespy.opensees as ops

   # Return sparse COO dictionary in Python (0-based indices)
   coo = ops.printA('-sparse', 0, '-ret')

   # Write exact sparse matrix to binary file and read it back
   ops.printA('-file', 'A.bin', '-sparse', 0, '-binary')
   with open('A.bin', 'rb') as f:
       raw = f.read()
   rows, cols, nnz, base = struct.unpack_from('=4q', raw, 0)
   off = struct.calcsize('=4q')
   row_idx = array.array('i'); row_idx.frombytes(raw[off : off + 4 * nnz]); off += 4 * nnz
   col_idx = array.array('i'); col_idx.frombytes(raw[off : off + 4 * nnz]); off += 4 * nnz
   values  = array.array('d'); values.frombytes(raw[off : off + 8 * nnz])
