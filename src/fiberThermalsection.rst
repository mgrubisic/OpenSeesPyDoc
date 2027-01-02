.. include:: sub.txt

=======================
 Fiber Thermal Section
=======================

.. function:: section('FiberThermal', secTag, <'-GJ', GJ>)
   :noindex:

   This command creates a ``FiberSectionThermal`` object (2D or 3D depending on the active model ``ndm``), also registered in Python under the Tcl-compatible alias ``'fiberSecThermal'`` in OpenSees-GRIT.
   The section response DOFs are ``[P, Mz]`` in 2D and ``[P, Mz, My, T]`` in 3D.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``'-GJ', GJ`` |float|              optional linear-elastic torsional stiffness (3D; default ``0.0``)
   ================================   ===========================================================================

.. code-block:: python

   ops.section('fiberSecThermal', 10)   # alias of 'FiberThermal'
   ops.fiber(0.0, 0.0, 0.01, matTag)    # (yLoc, zLoc, area, matTag)

.. note::


   #. Also registered under the alias ``'fiberSecThermal'`` in Python (OpenSees-GRIT).
   #. The commands below should be called after the section command to generate all the fibers in the section. Note that :doc:`fiber` inside a thermal fiber section expects four arguments ``(yLoc, zLoc, area, matTag)`` in both 2D and 3D.
   #. The patch and layer commands can be used to generate multiple fibers in a single command.

Commands to generate all fibers:

#. :doc:`fiber`
#. :doc:`patch`
#. :doc:`layer`