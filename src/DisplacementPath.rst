.. include:: sub.txt

====================================
 DisplacementPath Static Integrator
====================================

.. function:: integrator('DisplacementPath', nodeTag, dof, *increments)
              integrator('DisplacementPath', nodeTag, dof, '-file', fileName)
   :noindex:

   Constructs a ``DisplacementPath`` static integrator object (Hsu & Mo, 2010), ported from `OpenSees/xara <https://github.com/OpenSees/xara>`__. Like :doc:`displacementControl`, it determines the load factor increment :math:`\Delta \lambda` at each step so that a controlled node DOF attains a prescribed displacement increment, but reads the sequence of per-step increments directly from an inline list or an ASCII text file (ideal for reversed-cyclic loading protocols without rebuilding the integrator at every cycle reversal).

   =============================   ===========================================================================
   ``nodeTag`` |int|               tag of the node whose response controls the solution
   ``dof`` |int|                   degree of freedom at ``nodeTag`` being controlled (1 through ``ndf``)
   ``increments`` |listf|          sequence of displacement increments :math:`\Delta u_1, \Delta u_2, \dots` applied in successive ``analyze(1)`` steps
   ``'-file', fileName`` |str|     optional alternative to inline ``increments``: read whitespace-separated displacement increments from text file ``fileName``
   =============================   ===========================================================================

.. note::

   * Once ``currentStep`` exceeds the number of entries in the displacement path vector, subsequent steps use a zero increment and emit a warning.
   * ``DisplacementPath`` implements ``sendSelf``/``recvSelf`` and is registered in ``FEM_ObjectBrokerAllClasses``.

Example
^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # Reversed-cyclic displacement protocol applied directly in one integrator
   protocol = [0.005, 0.005, -0.010, -0.010, 0.015, 0.015]
   ops.integrator('DisplacementPath', 2, 1, *protocol)
   ops.analysis('Static')
   ops.analyze(len(protocol))

   # Alternatively, load increments from a text file
   # ops.integrator('DisplacementPath', 2, 1, '-file', 'cyclic_protocol.txt')

References
^^^^^^^^^^

#. Hsu, T.T.C. and Mo, Y.L. (2010). *Unified Theory of Concrete Structures*. John Wiley & Sons.

Code Written by: **J. Zhong**, ported from `OpenSees/xara <https://xara.dev>`__ into ``mgrubisic/OpenSees-Master``.
