.. include:: sub.txt

================================================
Adaptive Solvers (``openseespy.solvers``)
================================================

.. important::

   **Not yet publicly available.** ``openseespy.solvers`` was added after ``openseespy-grit`` 3.8.7.1, so the released wheels
   do not include it.

The built-in :mod:`openseespy.solvers` package bundled with ``openseespy-grit``
provides STKO-style adaptive static and dynamic analysis drivers directly inside
the wheel, requiring no external dependencies.

All four solvers share a unified convergence recovery engine:

1. **Primary step attempt** with the configured solution algorithm (default ``Newton``).
2. **Multi-algorithm fallback chain** at the same step size when the primary
   algorithm fails (``ModifiedNewton`` -> ``NewtonLineSearch(0.8)`` ->
   ``KrylovNewton`` -> ``SecantNewton('-numTerms', 3)`` -> ``BFGS`` ->
   ``ModifiedNewton('-initial')``), automatically restoring the primary
   algorithm afterwards. (In OpenSees-GRIT, ``BFGS`` is backed by the RAII-safe
   ``UpdateBFGS`` inverse-Hessian kernel with dynamic system-size reset and
   accurate ``LinearSOE::setX`` updates.)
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
automatically. For softening models with near-singular tangents, pass
``initial_tangent=True`` (always use ``DisplacementControl(..., '-initial')``)
or ``initial_tangent_fallback=True`` (try ``'-initial'`` on step failure before
cutting ``dU``):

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
``GeneralizedAlpha``, :doc:`GS4`, ``TRBDF2``, :doc:`ExplicitBathe`, etc.). When
an explicit integrator (such as ``ExplicitBathe`` or ``CentralDifference``) is
passed via ``integrator=(...)`` without an explicit ``preset`` or ``config``,
:func:`analyze_transient` automatically selects ``preset="explicit"`` to skip
ineffective implicit fallback chains:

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
       ``SecantNewton('-numTerms', 3)`` -> ``BFGS`` -> ``ModifiedNewton('-initial')``).
       Strict test tolerance is never relaxed.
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
   * - ``"explicit"``
     - For explicit transient integrators (e.g. :doc:`ExplicitBathe`, ``CentralDifference``):
       disables implicit quasi-Newton / line-search fallbacks and tolerance relaxation while
       retaining optional adaptive ``dt`` reduction and structured logging. Automatically
       selected when an explicit ``integrator`` tuple is passed to :func:`analyze_transient`
       without an explicit ``preset``.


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


Parallel HPC / MPI Execution (Supek & Padobran)
===============================================

When running parallel ``OpenSeesPy`` (``-DOPS_PARALLEL_PYTHON=ON`` /
``_PARALLEL_INTERPRETERS`` on Linux HPC clusters such as Srce Supek or
Padobran; see :doc:`compilehpc`), control MPI behavior explicitly with
``parallel_mode`` (and optional ``mpi_comm``):

.. list-table::
   :header-rows: 1
   :widths: 18 82

   * - ``parallel_mode``
     - Behavior
   * - ``"auto"`` *(default)*
     - Uses ``"distributed"`` when ``ops.getNP() > 1`` and ``"serial"`` when ``np == 1``.
   * - ``"distributed"``
     - For **one partitioned model** spread across MPI ranks (``ops.partition()``, ``Mumps``,
       ``ParallelNumberer``). Synchronizes step status ``ok``, iteration count ``num_iter``,
       and ``on_after_step`` error signals across all ranks on every step using
       ``mpi4py.MPI.COMM_WORLD.allreduce`` (or built-in ``ops.send`` / ``ops.recv`` /
       ``ops.Bcast`` when ``mpi4py`` is absent), preventing MPI deadlocks even when a
       callback or convergence failure occurs asymmetrically on a single rank. Automatically
       selects ``ParallelDisplacementControl`` and logs only on rank 0. Degrades cleanly to
       ``"serial"`` when run with 1 process.
   * - ``"independent"``
     - For **embarrassingly parallel IDA / MSA / Monte Carlo sweeps** where each MPI rank
       runs its own complete, unpartitioned model (no ``ops.partition()``). Disables all
       inter-rank MPI collectives, keeps serial ``DisplacementControl``, allows
       :func:`analyze_arc_length`, and prefixes logs with ``[rank k]``.
   * - ``"serial"``
     - Forces single-rank behavior without any MPI calls.

.. note::

   OpenSees does not provide distributed C++ implementations of
   ``MinUnbalDispNorm``, ``ArcLength``, ``ArcLength1``, or ``HSConstraint``.
   Attempting to run :func:`analyze_arc_length` in ``parallel_mode="distributed"``
   with ``np > 1`` therefore raises an explicit ``RuntimeError`` rather than
   silently hanging. Use :func:`analyze_displacement_control` for partitioned
   models, or ``parallel_mode="independent"`` for per-rank parametric sweeps.

Partitioned Model Example (Supek / Padobran, Domain Decomposition)
------------------------------------------------------------------

.. code-block:: python

   import openseespy.opensees as ops
   from openseespy.units.kN_m import m, mm, kN, s
   from openseespy.solvers import analyze_load_control, analyze_displacement_control, analyze_transient

   # Build model on all ranks, then partition with METIS
   ops.partition()
   ops.system("Mumps")
   ops.numberer("ParallelPlain")
   ops.constraints("Transformation")
   ops.test("NormDispIncr", 1.0e-6, 25)
   ops.algorithm("Newton")

   # 1. Gravity (lock-step MPI sync across all ranks)
   ops.analysis("Static")
   res_g = analyze_load_control(1.0, initial_num_incr=10, parallel_mode="distributed")

   # 2. Pushover (automatically uses ParallelDisplacementControl + MPI sync)
   res_p = analyze_displacement_control(
       control_node=top_node,
       control_dof=1,
       target_disps=[0.0, 120.0 * mm],
       trial_disp_incr=1.0 * mm,
       parallel_mode="distributed",
   )

   # 3. Nonlinear dynamic time-history (lock-step dt across all ranks)
   ops.analysis("Transient")
   res_t = analyze_transient(
       total_duration=25.0 * s,
       initial_dt=0.005 * s,
       integrator=("Newmark", 0.5, 0.25),
       parallel_mode="distributed",
   )

Embarrassingly Parallel IDA / MSA Sweep Example (1 Record per Rank)
-------------------------------------------------------------------

.. code-block:: python

   pid = ops.getPID()
   np = ops.getNP()

   for idx in range(pid, len(ground_motions), np):
       build_single_rank_model(ground_motions[idx])
       res = analyze_transient(
           total_duration=30.0 * s,
           initial_dt=0.01 * s,
           parallel_mode="independent",  # zero inter-rank MPI sync
       )

