.. include:: sub.txt

===============
VTKHDF Recorder
===============

.. _VTKHDFRecorder:

This command constructs a *whole model* VTKHDF recorder that writes the finite element mesh, node/element tags, and time-varying nodal and element field results directly into a single HDF5-based ``.vtkhdf`` file for high-performance visualization in `ParaView <https://www.paraview.org/>`_ (ParaView 5.12+ / 6.0+).

.. function:: recorder('VTKHDF', fileName, *respTypes, <'-dT', deltaT>, <'-rTolDt', rTolDt>, <'-region', regionTag>)
   :noindex:

   ================================   ===========================================================================
   ``fileName`` |str|                 output file path (typically ending in ``.vtkhdf``)
   ``respTypes`` |lists|              one or more response keywords to include in the VTKHDF dataset (see list below)
   ``'-dT', deltaT`` |float|          minimum domain time interval between recorded steps (optional; default ``0.0`` records every step)
   ``'-rTolDt', rTolDt`` |float|      relative tolerance on ``deltaT`` (optional; default ``1.0e-5``)
   ``'-region', regionTag`` |int|     restrict output to the nodes and elements of a previously defined :doc:`region` (optional; default records the entire model)
   ================================   ===========================================================================

Supported Response Keywords
---------------------------

Nodal responses:

* ``'disp'`` — nodal displacements
* ``'vel'`` — nodal velocities
* ``'accel'`` — nodal accelerations
* ``'reaction'`` — nodal reactions
* ``'mass'`` — nodal masses
* ``'unbalancedLoad'`` — nodal unbalanced loads

Element responses:

* ``'stress3D6'``, ``'strain3D6'`` — 6-component 3D continuum stresses and strains
* ``'stress2D3'``, ``'strain2D3'`` — 3-component 2D continuum stresses and strains
* ``'force2D'``, ``'force3D'`` — global element forces (2D / 3D)
* ``'localForce2D'``, ``'localForce3D'`` — local element forces (2D / 3D)

.. note::

   #. Requires an OpenSees / OpenSeesPy build compiled with HDF5 support (enabled in ``openseespy-grit`` and recent OpenSees 3.8+ builds).
   #. Element tags, node tags, force recording, and ``'-region'`` filtering were added in OpenSees PRs `#1561 <https://github.com/OpenSees/OpenSees/pull/1561>`__, `#1616 <https://github.com/OpenSees/OpenSees/pull/1616>`__, and `#1761 <https://github.com/OpenSees/OpenSees/pull/1761>`__.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.recorder('VTKHDF', 'model_results.vtkhdf', 'disp', 'accel', 'stress3D6', '-dT', 0.02)

.. seealso::

   :doc:`pvdRecorder`, :doc:`VTKRecorder`, :doc:`MPCORecorder`
