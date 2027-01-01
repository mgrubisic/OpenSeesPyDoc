.. include:: sub.txt

====================
PySimple1Gen Command
====================

.. _PySimple1Gen:

.. warning::

   **Tcl interpreter only.** ``PySimple1Gen`` is not available in the Python interpreter (OpenSeesPy). In Python, generate :doc:`PySimple1` materials programmatically with loops or helper scripts.

This command generates :doc:`PySimple1` uniaxial materials [Boulanger1999PyGen]_ for pre-defined :doc:`ZeroLength` p-y spring elements by writing Tcl definition files.

Tcl syntax:

.. code-block:: tcl

   PySimple1Gen $file1 $file2 $file3 $file4 $file5 <$file6>

========================   ===========================================================================
``file1`` |str|            input file with the soil and pile properties required to define the ``PySimple1`` materials
``file2`` |str|            input file with the nodes of the mesh
``file3`` |str|            input file with the ``zeroLength`` elements to which ``PySimple1`` materials are assigned (p-y elements)
``file4`` |str|            input file with the beam-column elements attached to the p-y elements
``file5`` |str|            output file to which the ``PySimple1`` materials are written
``file6`` |str|            output file to which the applied load patterns are written (optional)
========================   ===========================================================================

Discussion
----------

The files are structured so that they can be sourced by OpenSees from a master Tcl script: ``$file2``, ``$file3``, and ``$file4`` both supply the mesh geometry to ``PySimple1Gen`` and define the nodes, p-y ``zeroLength`` elements, and pile elements when sourced; ``$file5`` and ``$file6``, once generated, define the ``PySimple1`` materials and applied patterns when sourced.

References
----------

.. [Boulanger1999PyGen] Boulanger, R. W., Curras, C. J., Kutter, B. L., Wilson, D. W., and Abghari, A. (1999). "Seismic Soil-Pile-Structure Interaction Experiments and Analyses." *Journal of Geotechnical and Geoenvironmental Engineering*, ASCE, 125(9), 750-759.

Code developed by: Scott J. Brandenberg.

.. seealso::

   :doc:`PySimple1`, :doc:`TzSimple1Gen`, :doc:`ShallowFoundationGen`
