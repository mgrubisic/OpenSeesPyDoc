.. include:: sub.txt

=============================================================
 Companion Python Toolkit (Local & HPC)
=============================================================

.. important::

   **Not publicly available.** ``python_tools/`` (``opensees-stko``, ``openseespy-stubs`` and ``mpco_fast``) and ``hpc/`` are part of
   the OpenSees-GRIT source code, which is currently not public, and they are not in the released ``openseespy-grit`` wheels.
   The installation commands below need that source code.

The OpenSees-GRIT source code includes the pure-Python package ``opensees-stko`` under ``python_tools/`` (zero ``PyMpc`` / STKO dependency, serial and MPI-safe for both workstations and HPC clusters), plus PEP 561 IDE type stubs (``openseespy-stubs``).

Installation
------------

.. code-block:: bash

   pip install -e python_tools
   # Recommended: Level-1 mmap reader + Level-2 Parquet / Polars (Rust) + plotting:
   pip install -e "python_tools[fast,plot]"
   pip install -e "python_tools[all]"
   # Optional Level-3 native Rust (PyO3 + memmap2 + rayon) accelerator:
   pip install maturin && pip install --no-deps --no-build-isolation python_tools/mpco_fast
   # On HPC clusters (Srce Supek / Padobran):
   bash hpc/build_mpco_fast.sh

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

4. ``MPCORecorder`` Builder, 3-Level Fast Post-Processing & MPI Monitor (``mpco``, ``mpco_polars``, ``mpco_fast``, ``monitor``)
---------------------------------------------------------------------------------------------------------------------------------

* ``MPCORecorderConfig`` & ``add_mpco_recorder`` — validates ASCII-only HDF5 paths and ``-N`` / ``-E`` / ``-T`` / ``-R`` keywords, automatically formats ``<base>.part-<pid>.mpco`` and appends ``'-sync'`` when ``ops.getNP() > 1``.
* **Level 1 (``opensees_stko.mpco``)** — high-performance ``MPCOReader`` for single or multi-partition ``.part-*.mpco`` databases using low-level ``h5py.h5d``/``h5a`` scanning, zero-copy ``mmap`` row-selective reads via ``H5Dget_offset`` (with sorted-hyperslab fallback for compressed ASDEA files), multi-process partition parallelism (``workers="auto"``), automatic partition-boundary reduction (``AVG`` for kinematics, ``SUM`` for forces/reactions), element result extraction (``element_headers()``, ``get_element_history()``), and vectorized ``compute_interstory_drift``, ``compute_hysteretic_energy``, ``compute_envelopes``, and ``compute_base_shear``.
* **Level 2 (``opensees_stko.mpco_polars``, CLI ``stko-mpco-export``)** — lock-free parallel ``MPCO -> ZSTD Parquet`` ETL for single runs (``export_mpco_to_parquet``) and multi-record IDA/MSA suites of 10–500+ ground motions (``export_suite_to_parquet``, ``discover_suite_runs``, ``skip_existing=True``, optional ``float32``), paired with **Polars (Rust)** lazy/streaming analytics (``MPCOParquetAnalytics``, ``compute_drifts_polars``, ``compute_hysteretic_energy_polars``, ``join_and_compute_hysteretic_energy_polars``, ``compute_envelopes_polars``, and ``compute_ida_summary_polars``).
* **Level 3 (``python_tools/mpco_fast/``, Rust + PyO3 + ``memmap2`` + ``rayon``)** — optional native Rust ``abi3-py39`` backend automatically detected by ``MPCOReader(..., backend="auto")`` (``HAS_RUST_BACKEND``, ``mpco_fast_info()``): reusable ``MappedFile`` handles, GIL-free parallel multi-partition reads, **low-RAM streaming all-node envelopes** (``reader.get_nodal_envelopes()`` without materializing the full ``(n_steps, n_nodes, n_comp)`` tensor), and parallel 3D hysteretic energy & inter-story drift kernels.
* ``MonitorManager`` (``PlotMonitor``, ``StatisticsMonitor``, ``TimingMonitor``) — writes STKO-compatible ``.plt``, ``STKO_monitor_statistics.stats``, and ``STKO_time_monitor.tim`` files on rank 0 with MPI boundary ``SUM`` / ``AVG`` aggregation.

.. note::

   **Choosing between Levels 1, 2, and 3:** When ``mpco_fast`` is installed, ``MPCOReader(..., backend="auto")`` activates Level 3 automatically for direct ``.mpco`` reads, streaming all-node envelopes, and speeding up ``MPCO -> Parquet`` export. For multi-record IDA/MSA suites (tens or hundreds of ground motions), combine Level 3 + Level 2: export selected nodes/elements/drifts once on HPC with ``stko-mpco-export`` (shrinking multi-GB ``.mpco`` archives to compact ZSTD Parquet files), then run interactive lazy/streaming queries in Polars (Rust) in milliseconds. Full examples, PBS/SLURM scripts, and benchmarks are in ``hpc/MPCO_FAST_POSTPROCESSING.md`` (not publicly available).

5. Drop-in Safety Wrapper (``opensees_stko.safe_ops.SafeModel``)
----------------------------------------------------------------

Inspired by Xara's safer modeling conventions, ``SafeModel(ops, strict=True, auto_fix_parallel=False)`` wraps ``openseespy.opensees`` transparently (any unwrapped command delegates via ``__getattr__``) and catches silent OpenSeesPy failure modes early. In ``strict=True`` mode, unsafe calls raise ``SafeModelError``; with ``strict=False``, they emit a ``UserWarning`` on MPI rank 0 and continue.

Key capabilities:

* **Xara-style ``model()`` and explicit ``pattern=`` verification:** supports both ``m.model('basic', '-ndm', 3, '-ndf', 6)`` and ``m.model(ndm=3, ndf=6)``; passing ``pattern=tag`` to ``load()``, ``eleLoad()``, or ``sp()`` verifies that the referenced ``Plain`` pattern exists and is currently active (preventing silently misattached loads).
* **Chained MP-constraint detection (Issue `#1443 <https://github.com/OpenSees/OpenSees/issues/1443>`__):** tracks ``equalDOF``, ``rigidLink``, and ``rigidDiaphragm`` edges and flags 2-hop chains ``root -> mid -> leaf`` under :doc:`TransformationMethod` (or bare ``eigen()`` calls that fall back to ``Transformation``). Call ``m.detect_mp_chains()`` directly to inspect ``(root, mid, leaf, reversed_tag_order)`` tuples.
* **Eigenvalue / constraint guard:** blocks ``eigen('-fullGenLapack', ...)`` and ``'-symmBandLapack'`` when :doc:`Auto` or :doc:`PenaltyMethod` constraints are active (preventing spurious penalty modes at :math:`\lambda = 1.0`, :math:`T = 6.2832\ \text{s}`).
* **Parallel OpenSeesPy-MP guards:** prevents calling :doc:`partition` more than once, flags serial solvers (``UmfPack``, ``BandGeneral``, ``BandSPD``, ``ProfileSPD``, ``SuperLU``, ``FullGeneral``, ``SparseSYM``, ``Diagonal``) when ``np > 1``, flags (or automatically upgrades when ``auto_fix_parallel=True``) ``RCM``/``Plain`` to ``ParallelRCM``/``ParallelPlain`` and ``DisplacementControl``/``DistributedDisplacementControl`` to :doc:`ParallelDisplacementControl`, checks ASCII paths on :doc:`MPCORecorder`, and warns if a parallel ``MPCORecorder`` omits ``'-sync'``.
* **State inspection:** ``m.diagnostics()`` returns a dictionary of tracked dimensions, node/element counts, load patterns, detected MP chains, active handlers, and MPI rank/size.

.. code-block:: python

   import openseespy.opensees as ops
   from opensees_stko import SafeModel, SafeModelError

   m = SafeModel(ops, strict=True, auto_fix_parallel=True)
   m.wipe()
   m.model(ndm=3, ndf=6)
   m.timeSeries('Linear', 1)
   m.pattern('Plain', 1, 1)
   m.load(10, 0.0, 0.0, -100.0, 0.0, 0.0, 0.0, pattern=1)
   print(m.diagnostics())

6. PEP 561 Type Stubs (``openseespy-stubs`` & ``py.typed``)
-----------------------------------------------------------

Inspired by Xara's typed Python interface, ``python_tools/`` ships two PEP 561 typing assets installed automatically via ``pip install -e python_tools``:

* ``openseespy-stubs/opensees.pyi``: static type annotations covering core OpenSeesPy modeling, analysis, output, and parallel OpenSeesPy-MP commands (``getPID``, ``getNP``, ``barrier``, ``partition``, ``send``, ``recv``, ``Bcast``).
* ``opensees_stko/py.typed``: PEP 561 marker enabling full static type checking of ``opensees_stko`` modules (adaptive solvers, ``SafeModel``, ``MPCOReader``, ``EnergyBalanceTracker``) in VS Code (Pylance), PyCharm, and ``mypy``.
