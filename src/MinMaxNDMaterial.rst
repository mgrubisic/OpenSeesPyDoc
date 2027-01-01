.. include:: sub.txt

==========================
MinMax nDMaterial Wrapper
==========================

.. _MinMaxNDMaterial:

This command constructs a multi-dimensional ``MinMax`` wrapper material that monitors the strain of an underlying 3D :doc:`ndMaterial`. If the monitored strain falls below ``minStrain`` or exceeds ``maxStrain``, the material is marked as failed and subsequently returns zero stress and zero tangent stiffness.

.. function:: nDMaterial('MinMax', matTag, otherTag, <'-min', minStrain>, <'-max', maxStrain>)
   :noindex:

   ================================   ===========================================================================
   ``matTag`` |int|                   unique nDMaterial object tag
   ``otherTag`` |int|                 tag of a previously defined 3D :doc:`ndMaterial` to wrap
   ``'-min', minStrain`` |float|      minimum allowable strain threshold (optional; default ``-1.0e16``)
   ``'-max', maxStrain`` |float|      maximum allowable strain threshold (optional; default ``1.0e16``)
   ================================   ===========================================================================

.. note::

   #. The wrapped material ``otherTag`` must support a ``ThreeDimensional`` copy (or the corresponding stress state requested by the host element, such as ``PlaneStress2d`` or ``BeamFiber``).
   #. Added in OpenSees PRs `#1482 <https://github.com/OpenSees/OpenSees/pull/1482>`__ and `#1497 <https://github.com/OpenSees/OpenSees/pull/1497>`__.
   #. For the uniaxial counterpart, see :doc:`MinMax`.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.nDMaterial('ElasticIsotropic', 1, 3.0e7, 0.2)
   ops.nDMaterial('MinMax', 2, 1, '-min', -0.0035, '-max', 0.001)

.. seealso::

   :doc:`MinMax`, :doc:`InitialStateAnalysisWrapper`, :doc:`InitStrainNDMaterial`, :doc:`InitStressNDMaterial`
