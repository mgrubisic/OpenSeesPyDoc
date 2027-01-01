.. include:: sub.txt

=================
 analyze command
=================

.. function:: analyze(numIncr=1, dt=0.0, dtMin=0.0, dtMax=0.0, Jd=0)

   Perform the analysis. Return ``0`` if successful, ``<0`` if **NOT** successful

   ===============================   ======================================================================================
   ``numIncr`` |int|                 Number of analysis steps to perform. (required except for :ref:`PFEM-Analysis`)
   ``dt`` |float|                    Time-step increment. (required for Transient analysis and VariableTransient analysis.`)
   ``dtMin`` |float|                 Minimum time steps. (required for VariableTransient analysis)
   ``dtMax`` |float|                 Maximum time steps (required for VariableTransient analysis)
   ``Jd`` |float|                    Number of iterations user would like performed at each step. The variable transient analysis will change current time step if last analysis step took more or less iterations than this to converge (required for VariableTransient analysis)
   ===============================   ======================================================================================

.. note::

   In OpenSees 3.8+, transient ``analyze`` also supports an optional ending time argument in Tcl/Python workflows (PRs `#1661 <https://github.com/OpenSees/OpenSees/pull/1661>`__, `#1662 <https://github.com/OpenSees/OpenSees/pull/1662>`__).


