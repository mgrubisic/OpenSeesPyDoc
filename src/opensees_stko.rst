.. include:: sub.txt

=============================================================
 ``opensees_stko`` Companion Python Toolkit (Local & HPC)
=============================================================

The `mgrubisic/OpenSees-Master <https://github.com/mgrubisic/OpenSees-Master>`_ repository includes the pure-Python package ``opensees-stko`` under ``python_tools/`` (zero ``PyMpc`` / STKO dependency, serial and MPI-safe for both workstations and HPC clusters), plus PEP 561 IDE type stubs (``openseespy-stubs``).

Installation
------------

.. code-block:: bash

   pip install -e python_tools
   # Optional extras for HDF5 MPCO reading, headless plotting, and MPI:
   pip install -e "python_tools[hdf5,plot]"
   pip install -e "python_tools[all]"

Installing ``python_tools`` also installs ``openseespy-stubs`` (PEP 561 ``.pyi`` stubs) into ``site-packages``, enabling IDE autocomplete and static type checking for ``import openseespy.opensees as ops`` (including parallel OpenSeesPy-MP commands) in VS Code (Pylance), PyCharm, and mypy.

1. Adaptive Analysis Solvers (``opensees_stko.adaptive``)
---------------------------------------------------------

Pure-Python translations of ASDEA STKO's adaptive convergence templates enhanced with a configurable multi-algorithm fallback chain (``default_algorithm_fallbacks()``: ``ModifiedNewton`` → ``NewtonLineSearch(0.8)`` → ``KrylovNewton`` → ``BFGS`` → ``ModifiedNewton('-initial')``), optional temporary test tolerance relaxation, pre/post-step hooks, and automatic MPI rank-0 logging:

* ``AdaptiveTransient`` — adaptive (or fixed-step) transient dynamic analysis (``template_trans_rev.tcl``).
* ``AdaptiveDisplacementControl`` — adaptive monotonic pushover or reversed cyclic displacement control (``template_dc_rev.tcl``); automatically selects :doc:`ParallelDisplacementControl` when ``ops.getNP() > 1``.
* ``AdaptiveLoadControl`` — adaptive static load control / gravity staging (``template_lc_rev.tcl``).

.. figure:: ../_static/opensees_stko/adaptive_transient_flowchart.png
   :align: center
   :width: 92%

   Flowchart of ``AdaptiveTransient`` (adaptive time-stepping, hooks, and custom error control).

.. figure:: ../_static/opensees_stko/adaptive_displacement_control_flowchart.png
   :align: center
   :width: 92%

   Flowchart of ``AdaptiveDisplacementControl`` (outer cycle loop, inner adaptive loop, and auto MPI integrator selection).

.. figure:: ../_static/opensees_stko/adaptive_load_control_flowchart.png
   :align: center
   :width: 92%

   Flowchart of ``AdaptiveLoadControl`` (gravity staging and force-controlled static analysis).

.. figure:: ../_static/opensees_stko/adaptive_attempt_step_and_factor_flowchart.png
   :align: center
   :width: 96%

   Shared convergence recovery pipeline (``_attempt_step``) and STKO adaptive step-factor equations.

2. Energy Balance Tracking & Reader (``opensees_stko.energy_balance``)
----------------------------------------------------------------------

* ``EnergyBalanceTracker`` — step-by-step incremental energy balance for standard OpenSeesPy and OpenSeesPy-MP (``Input``, ``Kinetic``, ``Strain``, ``RayleighAlphaM``, ``RayleighBetaK``, ``Error``), MPI-safe without double-counting shared partition-boundary nodes, flushing STKO-compatible ``.ebal`` CSV rows. When ``max_error_percent`` is set, exceeding the threshold automatically signals the adaptive solver to reduce the next increment.
* ``EnergyBalanceData`` — zero-dependency incremental ``.ebal`` CSV reader compatible with both ``EnergyBalanceTracker`` and ASDEA STKO ``energyBalance`` outputs.

3. Automated Code / IDA / MSA NLTH Suites (``edp_observer`` & ``edp_monitor``)
------------------------------------------------------------------------------

* ``EdpObserver`` — attaches to ``AdaptiveTransient`` via ``on_after_step``, tracks peak scalar EDPs (``IDR``, ``RDR``, ``PFA``, ``PFV``, ``BaseShear``, plus custom callables), aggregates across MPI partitions, and atomically writes ``.edp`` JSON records.
* ``SuiteManifest`` — writes ``runs.json`` suite manifests for ``'code'``, ``'ida'``, and ``'msa'`` methodologies.
* ``opensees_stko.edp_monitor`` — integrates ASDEA's ``PyMpc``-free ``STKOEdpMonitor``:

  * Pure-Python cross-suite aggregator (``nlth_edp_aggregate.py``: per-level fractiles, IDA spaghetti curves, and Baker 2015 binomial MLE lognormal collapse fragility).
  * Realtime run classifier (``edp_realtime.py``: ``LIVE`` / ``DONE_OK`` / ``DONE_COLLAPSE``).
  * Headless HPC CLI: ``stko-edp-aggregate <suite_dir> --edp IDR --collapse-drift 0.10 --plot ida.png``.
  * Standalone desktop live GUI: ``python -m opensees_stko.edp_monitor <suite_dir>``.

4. ``MPCORecorder`` Builder / HDF5 Reader & MPI Monitor (``mpco``, ``monitor``)
--------------------------------------------------------------------------------

* ``MPCORecorderConfig`` & ``add_mpco_recorder`` — validates ASCII-only HDF5 paths and ``-N`` / ``-E`` / ``-T`` / ``-R`` keywords, automatically formats ``<base>.part-<pid>.mpco`` and appends ``'-sync'`` when ``ops.getNP() > 1``.
* ``MPCOReader`` — pure-Python ``h5py`` reader for single or multi-partition ``.part-*.mpco`` databases with automatic partition-boundary reduction (``AVG`` for kinematics, ``SUM`` for forces/reactions).
* ``MonitorManager`` (``PlotMonitor``, ``StatisticsMonitor``, ``TimingMonitor``) — writes STKO-compatible ``.plt``, ``STKO_monitor_statistics.stats``, and ``STKO_time_monitor.tim`` files on rank 0 with MPI boundary ``SUM`` / ``AVG`` aggregation.

5. Drop-in Safety Wrapper (``opensees_stko.safe_ops.SafeModel``)
----------------------------------------------------------------

Inspired by Xara's safer modeling conventions, ``SafeModel(ops, strict=True)`` catches silent OpenSeesPy errors early:

* Explicit ``pattern=`` validation on ``load()``, ``eleLoad()``, and ``sp()``.
* Automatic detection of chained MP constraints (Issue `#1443 <https://github.com/OpenSees/OpenSees/issues/1443>`__) under :doc:`TransformationMethod`.
* Blocks incompatible ``eigen('-fullGenLapack', ...)`` / ``'-symmBandLapack'`` calls when :doc:`Auto` or :doc:`PenaltyMethod` constraints are active.
* Parallel OpenSeesPy-MP guards: prevents double :doc:`partition`, flags serial numberers/solvers and non-MP displacement-control integrators when ``np > 1`` (with optional ``auto_fix_parallel=True``), and checks ASCII paths on :doc:`MPCORecorder`.
