.. include:: sub.txt

==================
 analysis command
==================

.. function:: analysis(analysisType, <'-noWarnings'>, <'-numSubLevels', numSubLevels, '-numSubSteps', numSubSteps>)

   This command is used to construct the Analysis object, which defines what type of analysis is to be performed.



   * determine the predictive step for time t+dt
   * specify the tangent matrix and residual vector at any iteration
   * determine the corrective step based on the displacement increment dU

   ================================   ===========================================================================
   analysisType |str|                 char string identifying type of analysis object
                                      to be constructed. Currently 3 valid options:

				      #. ``'Static'`` - for static analysis
				      #. ``'Transient'`` - for transient analysis constant time step
				      #. ``'VariableTransient'`` - for transient analysis with variable time step
				      #. ``'PFEM'`` - for :ref:`PFEM-Analysis`.
   ================================   ===========================================================================

   Optional arguments:

   * ``'-noWarnings'``: do not print the warnings for components that have not been created.
   * ``'-numSubLevels', numSubLevels`` |int|: **Transient** only: number of times a failed step is subdivided (default = 0, no subdivision).
   * ``'-numSubSteps', numSubSteps`` |int|: **Transient** only: number of substeps a failed step, or substep, is divided into (default = 10).

.. note::

   If the component objects are not defined before hand, the command automatically creates default component objects and issues warning messages to this effect. The number of warning messages depends on the number of component objects that are undefined.
