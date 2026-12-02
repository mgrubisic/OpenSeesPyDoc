.. include:: sub.txt

===========================
 Material Testing Commands
===========================

The material testing environment is separate from the OpenSees domain, and allows for simple tests to be performed on OpenSees materials. In order to use the material testing commands, the test material must first be specified with ``testUniaxialMaterial``.

.. function:: testUniaxialMaterial(matTag)
   :noindex:

   ====================   ====================================
   ``matTag`` |int|       unique uniaxial material tag
   ====================   ====================================

Once the test material is specified, the strain value can be set with the ``setStrain`` command. This command sets and commits the strain to the material.

.. function:: setStrain(strain, strainRate=0.0)
   :noindex:

   ========================   ====================================================
   ``strain`` |float|         the strain to be applied to the material
   ``strainRate`` |float|     the strain rate (optional, default = 0.0)
   ========================   ====================================================

Alternatively, the trial strain can be set with the ``setTrialStrain`` command and then later committed with ``commitState``.

.. function:: setTrialStrain(strain, strainRate=0.0)
   :noindex:

   ========================   ====================================================
   ``strain`` |float|         the trial strain to be applied to the material
   ``strainRate`` |float|     the strain rate (optional, default = 0.0)
   ========================   ====================================================

.. function:: commitState()
   :noindex:

   Commits the current trial state of the test material.

Once the material strain is set, information about the state of the material can be queried:

.. function:: getStrain()
   :noindex:

   Returns the strain inputted with ``setStrain`` or ``setTrialStrain``.

.. function:: getStress()
   :noindex:

   Returns the stress corresponding to the inputted strain.

.. function:: getTangent()
   :noindex:

   Returns the tangent stiffness corresponding to the inputted strain.

.. function:: getDampTangent()
   :noindex:

   Returns the damping tangent.

Example
^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   ops.uniaxialMaterial('Steel01', 1, 250.0, 200000.0, 0.01)

   ops.testUniaxialMaterial(1)
   for eps in [0.0005, 0.001, 0.002, 0.004, 0.0, -0.002]:
       ops.setStrain(eps)
       print(ops.getStrain(), ops.getStress(), ops.getTangent())

.. note::

   * The testing commands for uniaxial materials documented above are the ones registered in the OpenSeesPy interpreter of version 3.8.6 (``openseespy-grit``).
   * The Tcl interpreter also offers ``testNDMaterial``, ``testSection`` and ``getResponse`` in the basic testing environment; these are **not** available in OpenSeesPy. For direct testing of ``nDMaterial`` objects from Python use the :doc:`NDTest` command, which provides strain control (``SetStrain``), state management (``CommitState``), tangent and response queries, and runtime parameter updates.

NDTest Commands for Direct Material Testing
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

For more advanced and direct testing of nDMaterial objects, OpenSees provides the :doc:`NDTest` command, which offers additional functionality beyond the basic material testing environment:

- Direct strain control with ``ops.NDTest('SetStrain', ...)``
- State management with ``ops.NDTest('CommitState', ...)``
- Parameter updates during runtime
- Enhanced response queries
- Real-time material state inspection

.. code-block:: python

   ops.nDMaterial('ElasticIsotropic', 1, 200000, 0.3)

   ops.NDTest('SetStrain', 1, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)
   stress = ops.NDTest('GetStress', 1)
   ops.NDTest('CommitState', 1)
   # Additional capabilities:
   tangent = ops.NDTest('GetTangentStiffness', 1)
   ops.NDTest('UpdateDoubleParameter', 1, 1, 2.1e-5)

See :doc:`NDTest` and :doc:`NDTest_examples` for the complete documentation.
