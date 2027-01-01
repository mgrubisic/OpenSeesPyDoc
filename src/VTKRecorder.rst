.. include:: sub.txt

============
VTK Recorder
============

.. _vtkRecorder:

.. warning::

   **Tcl interpreter only.** The ``vtk`` recorder is available in the Tcl interpreter only. In Python (OpenSeesPy), use :doc:`pvdRecorder` (which writes the same ``.pvd``/``.vtu`` VTK XML files) or :doc:`VTKHDFRecorder` (which writes a single modern ``.vtkhdf`` HDF5 file for ParaView).

This command constructs a *whole model* VTK recorder that writes the mesh of the model and selected nodal and element responses in the VTK XML format for visualization in `ParaView <https://www.paraview.org/>`_. It creates a ParaView collection file ``$baseName.pvd`` and one ``.vtu`` file per recorded step inside the directory ``$baseName``.

Tcl syntax:

.. code-block:: tcl

   recorder vtk $baseName $respType1 $respType2 ... <eigen $mode> <-precision $nSD> <-dT $deltaT> <eleResponse $arg1 $arg2 ...>

================================   ===========================================================================
``baseName`` |str|                 base name of the collection file (``$baseName.pvd``) and output folder holding the ``.vtu`` files
``respType`` |str|                 nodal response to record: ``disp``, ``vel``, ``accel``, ``reaction``, ``mass``, or ``unbalancedLoad``; ``disp2``, ``vel2``, ``accel2``, ``reaction2`` and ``disp3``, ``vel3``, ... record only the first 2 or 3 components
``mode`` |int|                     record the shape of mode ``mode`` (after an :doc:`eigen` command)
``nSD`` |int|                      number of significant digits written (optional; default ``10``)
``deltaT`` |float|                 minimum time interval between recorded steps (optional; default records every step)
``arg1, arg2, ...`` |list|         element response arguments passed to elements (same as :doc:`elementRecorder`, e.g. ``localForce``)
================================   ===========================================================================

.. note::

   #. ``eleResponse`` consumes all remaining arguments, so it must appear last.
   #. Only one ``eigen`` option is supported; to record multiple mode shapes, use :doc:`pvdRecorder`.
   #. The recorder type keyword may also be capitalized as ``VTK``.

Example
-------

.. code-block:: tcl

   recorder vtk results disp accel -dT 0.1

.. seealso::

   :doc:`pvdRecorder`, :doc:`VTKHDFRecorder`, :doc:`MPCORecorder`
