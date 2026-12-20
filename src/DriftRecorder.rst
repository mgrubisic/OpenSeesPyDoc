.. include:: sub.txt

================
 Drift Recorder
================

.. function:: recorder('Drift', '-file', fileName, '-xml', fileName, '-binary', fileName, '-float32', '-float64', '-fileCSV', fileName, '-precision', nSD, '-time', '-dT', deltaT, '-closeOnWrite', '-iNode', *iNodes, '-jNode', *jNodes, '-dof', dof, '-perpDirn', perpDirn)
   :noindex:

   This command is used to construct a Drift recorder, which records the drift between pairs of nodes at every converged step. The drift is the difference between the displacements of the two nodes in a given degree-of-freedom, divided by the distance between the nodes in a perpendicular direction. It is typically used to record the inter-story drift of a building.

   =================================   ========================================================================================================================================
   ``fileName`` |str|                  name of the file to which output is sent: a text file (-file), XML file (-xml), binary file (-binary) or comma-separated file (-fileCSV)
   ``'-float32' / '-float64'`` |str|   binary output storage precision (optional; requires ``'-binary'``). ``'-float32'`` stores 32-bit floats; ``'-float64'`` (default) stores 64-bit doubles. Place before the response arguments; analysis calculations remain double precision.
   ``nSD`` |int|                       number of significant digits written (optional: default = 6)
   ``-time`` |str|                     write the domain time in the first column of each line (optional)
   ``deltaT`` |float|                  record only when at least this much time has passed since the last record (optional: default = record every step)
   ``-closeOnWrite`` |str|             open and close the file at every write (optional)
   ``iNode1 iNode2 ...`` |listi|       tags of the first node of each pair
   ``jNode1 jNode2 ...`` |listi|       tags of the second node of each pair
   ``dof`` |int|                       degree-of-freedom in which the relative displacement is measured (1 through **ndf**)
   ``perpDirn`` |int|                  direction in which the distance between the nodes is measured: 1 (X), 2 (Y) or 3 (Z)
   =================================   ========================================================================================================================================

The drift recorded for each pair of nodes **i** and **j** is:

.. math::

   \text{drift} = \frac{U_j(dof) - U_i(dof)}{\left| X_j(perpDirn) - X_i(perpDirn) \right|}

where :math:`U` is the displacement and :math:`X` the coordinate of a node.

.. note::

   #. The number of nodes after **-iNode** must equal the number after **-jNode**. The pairs are formed in order: the first iNode with the first jNode, and so on.
   #. A pair whose two nodes have the same coordinate in direction **perpDirn** is skipped, as the drift cannot be computed.
   #. Each line of the output contains the drift of each pair in turn. With **-time** the line starts with the time.
   #. The record type **EnvelopeDrift**, with the same arguments, records the minimum, maximum and maximum absolute drift over the analysis instead, as the envelopeNodeRecorder does for nodal responses.

Example
^^^^^^^

The following example records, in the file ``drift.out``, the drift in the **x** (**1**) direction between nodes **1** and **3**, and between nodes **2** and **4**, using the distance between the nodes in the **y** (**2**) direction, i.e. the story height.

.. code-block:: python

   ops.recorder('Drift', '-file', 'drift.out', '-time', '-iNode', 1, 2, '-jNode', 3, 4, '-dof', 1, '-perpDirn', 2)

Code Developed by: **Michael H. Scott**
