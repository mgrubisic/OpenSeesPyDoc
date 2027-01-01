.. include:: sub.txt

====================
TzSimple1Gen Command
====================

.. _TzSimple1Gen:

.. warning::

   **Tcl interpreter only.** ``TzSimple1Gen`` is not available in the Python interpreter (OpenSeesPy). In Python, generate :doc:`TzSimple1` materials programmatically with loops or helper scripts.

This command generates :doc:`TzSimple1` uniaxial materials [Boulanger1999TzGen]_ for pre-defined :doc:`ZeroLength` t-z spring elements by writing Tcl definition files.

Tcl syntax:

.. code-block:: tcl

   TzSimple1Gen $file1 $file2 $file3 $file4 $file5 <$file6>

========================   ===========================================================================
``file1`` |str|            input file with the soil and pile properties required to define the ``TzSimple1`` materials
``file2`` |str|            input file with the nodes of the mesh
``file3`` |str|            input file with the ``zeroLength`` elements to which ``TzSimple1`` materials are assigned (t-z elements)
``file4`` |str|            input file with the beam-column elements attached to the t-z elements
``file5`` |str|            output file to which the ``TzSimple1`` materials are written
``file6`` |str|            output file to which the applied load patterns are written (optional)
========================   ===========================================================================

Discussion
----------

The files are structured so that they can be sourced by OpenSees from a master Tcl script: ``$file2``, ``$file3``, and ``$file4`` both supply the mesh geometry to ``TzSimple1Gen`` and define the nodes, t-z ``zeroLength`` elements, and pile elements when sourced; ``$file5`` and ``$file6``, once generated, define the ``TzSimple1`` materials and applied patterns when sourced.

References
----------

.. [Boulanger1999TzGen] Boulanger, R. W., Curras, C. J., Kutter, B. L., Wilson, D. W., and Abghari, A. (1999). "Seismic Soil-Pile-Structure Interaction Experiments and Analyses." *Journal of Geotechnical and Geoenvironmental Engineering*, ASCE, 125(9), 750-759.

Code developed by: Scott J. Brandenberg.

.. seealso::

   :doc:`TzSimple1`, :doc:`PySimple1Gen`, :doc:`ShallowFoundationGen`
