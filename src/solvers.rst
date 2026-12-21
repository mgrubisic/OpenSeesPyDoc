.. include:: sub.txt

================================================
Adaptive Solvers (``openseespy.solvers``)
================================================

The built-in :mod:`openseespy.solvers` package bundled with ``openseespy-grit``
provides STKO-style adaptive static and dynamic analysis drivers directly inside
the wheel, requiring no external dependencies.

All four solvers share a unified convergence recovery engine:

1. **Primary step attempt** with the configured solution algorithm (default ``Newton``).
2. **Multi-algorithm fallback chain** at the same step size when the primary
   algorithm fails (``ModifiedNewton`` -> ``NewtonLineSearch(0.8)`` ->
   ``KrylovNewton`` -> ``BFGS`` -> ``ModifiedNewton('-initial')``), automatically
   restoring the primary algorithm afterwards.
3. **Optional temporary test-tolerance relaxation** (``relaxed_tol_factor > 1.0``
   with ``primary_test``) as a last resort before cutting the step size,
   immediately restoring the strict tolerance on recovery.
4. **STKO adaptive step-size control**: scales the step factor down on failure
   (or non-zero ``on_after_step`` error signal) and smoothly scales it back up
   toward ``max_factor`` when convergence requires fewer iterations than
   ``desired_iter``.
5. **MPI / OpenSeesPy-MP awareness**: logs only on rank 0 and automatically
   selects ``ParallelDisplacementControl`` when ``ops.getNP() > 1``.


Quick Start
===========

.. code-block:: python

   import openseespy.opensees as ops
   from openseespy.units.kN_m import m, mm, kN, s
   from openseespy.solvers import (
       analyze_load_control,
       analyze_displacement_control,
       analyze_transient,
       analyze_arc_length,
   )

You do not need to pass ``ops`` manually: :mod:`openseespy.solvers` binds to
``openseespy.opensees`` automatically (an explicit ``ops=...`` keyword argument
is also supported for custom wrappers or raw CMake builds).


1. Static Load Control (``analyze_load_control`` / ``AdaptiveLoadControl``)
---------------------------------------------------------------------------

Ideal for gravity initialization and monotonic static load ramping:

.. code-block:: python

   # After defining model, gravity pattern, constraints, numberer, system,
   # test, algorithm, and ops.analysis("Static"):
   res = analyze_load_control(
       total_duration=1.0,
       initial_num_incr=10,
       preset="stko",
   )
   print(res.converged, res.total_increments, res.total_retries, res.algorithm_counts)

You can also specify ``initial_dlambda=0.05`` instead of ``initial_num_incr``.


2. Static Displacement Control (``analyze_displacement_control`` / ``AdaptiveDisplacementControl``)
---------------------------------------------------------------------------------------------------

Supports both monotonic pushover and multi-cycle quasi-static testing protocols.
Under MPI (``ops.getNP() > 1``), ``ParallelDisplacementControl`` is chosen
automatically:

.. code-block:: python

   # Monotonic pushover to 120 mm
   res = analyze_displacement_control(
       control_node=top_node,
       control_dof=1,
       target_disps=[0.0, 120.0 * mm],
       trial_disp_incr=1.0 * mm,
       preset="stko",
   )

   # Cyclic quasi-static loading protocol
   res = analyze_displacement_control(
       control_node=top_node,
       control_dof=1,
       target_disps=[0.0, 10*mm, -10*mm, 25*mm, -25*mm, 50*mm, -50*mm, 0.0],
       trial_disp_incr=0.5 * mm,
       preset="stko",
   )


3. Nonlinear Dynamic Transient (``analyze_transient`` / ``AdaptiveTransient``)
------------------------------------------------------------------------------

Works with any OpenSees transient integrator (``Newmark``, ``HHT``,
``GeneralizedAlpha``, :doc:`GS4`, ``TRBDF2``, :doc:`ExplicitBathe`, etc.):

.. code-block:: python

   res = analyze_transient(
       total_duration=30.0 * s,
       initial_dt=0.01 * s,
       integrator=("Newmark", 0.5, 0.25),  # optional; keeps current integrator if omitted
       preset="stko",
   )


4. Path-Following / Arc-Length (``analyze_arc_length`` / ``AdaptiveArcLength``)
-------------------------------------------------------------------------------

Traverses limit points, snap-through, and snap-back equilibrium paths using
``MinUnbalDispNorm`` (including Xara's cumulative Clarke-Hancock sign tracker
``-detCumulative``), ``ArcLength``, ``ArcLength1``, or ``HSConstraint``.
Internal integrator sign-tracking history is preserved whenever the step factor
remains unchanged:

.. code-block:: python

   ops.system("UmfPack02", "-det")
   ops.test("NormUnbalance", 1.0e-8, 25)
   ops.algorithm("Newton")
   ops.analysis("Static")

   res = analyze_arc_length(
       total_steps=100,
       initial_arc_length=0.5,
       method="MinUnbalDispNorm",
       det_cumulative=True,
       preset="stko",
   )


Presets (``preset=...`` and ``AdaptiveConfig``)
===============================================

.. list-table::
   :header-rows: 1
   :widths: 16 84

   * - Preset
     - Behavior
   * - ``"stko"`` *(default)*
     - Adaptive stepping (``desired_iter=5``, ``max_iter=25``, ``min_factor=1e-4``,
       ``max_factor_increment=1.5``) with primary ``Newton`` and full fallback chain
       (``ModifiedNewton`` -> ``NewtonLineSearch(0.8)`` -> ``KrylovNewton`` ->
       ``BFGS`` -> ``ModifiedNewton('-initial')``). Strict test tolerance is never relaxed.
   * - ``"aggressive"``
     - Everything in ``"stko"`` (with ``min_factor=1e-5``, ``desired_iter=6``, ``max_iter=30``)
       plus temporary tolerance relaxation (``relaxed_tol_factor=10.0``) when ``test`` /
       ``primary_test`` is supplied, restoring the strict test immediately afterwards.
   * - ``"strict"``
     - Adaptive step-size control only, keeping the caller's configured algorithm and
       strict test tolerance with no fallback chain.
   * - ``"fixed"``
     - Non-adaptive fixed step size (``adaptive=False``) with structured logging and
       :class:`AnalysisResult` output.


Advanced Usage: Custom Configuration & Callbacks
================================================

Every solver accepts an :class:`AdaptiveConfig` object as well as
``on_before_step`` and ``on_after_step`` callbacks receiving a :class:`StepState`
snapshot. If any ``on_after_step`` callback returns a non-zero integer, the
solver reduces the step factor for the next increment (mirroring STKO's
``STKO_VAR_afterAnalyze_done`` custom error control):

.. code-block:: python

   from openseespy.solvers import (
       AdaptiveConfig,
       AdaptiveTransient,
       AlgorithmSpec,
       default_algorithm_fallbacks,
   )

   cfg = AdaptiveConfig(
       desired_iter=6,
       max_iter=30,
       min_factor=1.0e-5,
       max_factor=1.0,
       max_factor_increment=1.5,
       primary_algorithm=AlgorithmSpec("Newton"),
       fallback_algorithms=default_algorithm_fallbacks(),
       primary_test=("NormDispIncr", 1.0e-6, 30),
       relaxed_tol_factor=10.0,
       print_every=10,
       raise_on_failure=True,
   )

   roof_disp = []

   def collect_roof(state):
       roof_disp.append((state.time, ops.nodeDisp(top_node, 1)))
       return 0

   solver = AdaptiveTransient(
       total_duration=20.0 * s,
       initial_dt=0.005 * s,
       config=cfg,
       on_after_step=[collect_roof],
       record_history=True,
   )
   res = solver.run()


Return Value (``AnalysisResult``)
=================================

Every solver returns an :class:`AnalysisResult` dataclass with the fields:

* ``converged`` (``bool``): ``True`` if the full target duration, displacement protocol, or step count completed.
* ``completed_time`` (``float``): final reached time, pseudo-time, or load factor.
* ``target_time`` (``float``): target duration, pseudo-time, or step count.
* ``total_increments`` (``int``): number of converged increments.
* ``total_retries`` (``int``): number of failed attempts that triggered step reduction.
* ``max_iterations_seen`` (``int``): peak iteration count across all converged steps.
* ``min_factor_seen`` (``float``): smallest step factor encountered during the run.
* ``algorithm_counts`` (``dict[str, int]``): count of converged steps solved by each algorithm.
* ``message`` (``str``): ``"SUCCESS"`` or diagnostic failure message.
* ``history`` (``list[StepState]``): per-step snapshots when ``record_history=True``.
