.. include:: sub.txt

================================================
 Compiling Parallel OpenSeesPy-MP on Linux HPC
================================================

.. important::

   **Not publicly available.** The build option ``-DOPS_PARALLEL_PYTHON=ON`` and the scripts and guides in ``hpc/`` are part of
   the OpenSees-GRIT source code, which is currently not public. They are not in the official OpenSees repository, and the released
   ``openseespy-grit`` wheels are serial.

In the OpenSees-GRIT source code, the CMake build system supports building a parallel MPI-enabled ``OpenSeesPy`` extension (``_PARALLEL_INTERPRETERS``) via the option ``-DOPS_PARALLEL_PYTHON=ON`` (linking MPI, METIS 5 with 32-bit ``idx_t``, MUMPS 5.5.1, ScaLAPACK/BLAS, OpenMP, and HDF5 for :doc:`MPCORecorder`).

Turnkey build scripts and OpenPBS job templates are provided in ``hpc/`` for two Srce HPC clusters:

* **Srce Supek** (HPE Cray EX2500, 2× AMD EPYC 7763 Zen 3 / 128 physical cores per node, HPE Cray Slingshot 200 Gbps, Cray MPICH 8.1.26, Cray LibSci, Cray HDF5 1.14.3.5):
  ``hpc/build_supek_mp.sh``, ``hpc/run_supek_mp.pbs``, ``hpc/SUPEK_MP.md``.
* **Srce Padobran** (2× AMD EPYC 7713 Zen 3 / 128 cores and 486 GB RAM per node, OpenMPI 4.1.1, OpenBLAS 0.3.21, ScaLAPACK 2.1.0, HDF5 1.14.6):
  ``hpc/build_padobran_mp.sh``, ``hpc/run_padobran_mp.pbs``, ``hpc/PADOBRAN_MP.md``.

Key Build Options
-----------------

* **Target architecture flags (``ARCH_FLAGS``):** Defaults to ``-O3 -march=znver3 -fno-math-errno -fno-stack-protector -fPIC`` (IEEE-754 safe Zen 3 Milan optimizations, overridable via ``ARCH_FLAGS=...``).
* **Optional Intel oneAPI MKL backend (``USE_MKL=1``):** Default builds link Cray LibSci (Supek) or OpenBLAS + ScaLAPACK (Padobran). Setting ``USE_MKL=1`` loads ``utils/intel-oneapi-mkl`` (2023.1.0 on Supek, 2023.2.0 on Padobran) and links LP64 GNU-threaded MKL BLAS/LAPACK/ScaLAPACK with automatic ``RPATH``.
* **CMake configure flags (core):**

  .. code-block:: bash

     cmake -S . -B build-mp \
       -DCMAKE_BUILD_TYPE=Release \
       -DOPS_PARALLEL_PYTHON=ON \
       -DCMAKE_C_FLAGS="-O3 -march=znver3 -fno-math-errno -fno-stack-protector -fPIC" \
       -DCMAKE_CXX_FLAGS="-O3 -march=znver3 -fno-math-errno -fno-stack-protector -fPIC" \
       -DCMAKE_Fortran_FLAGS="-O3 -march=znver3 -fPIC -fallow-argument-mismatch" \
       -DMETIS_DIR="$DEPS_DIR/metis" \
       -DMUMPS_DIR="$DEPS_DIR/mumps"
     cmake --build build-mp --target OpenSeesPy -j 16

Cluster-Specific Execution Notes
--------------------------------

.. important::

   * **Supek (Cray PALS ``mpiexec`` & Python venv):** Cray PALS calls ``realpath()`` on ``venv/bin/python``, resolving the symlink to the system Python binary so ``pyvenv.cfg`` is not seen. Always export ``PYTHONPATH`` to the venv ``site-packages`` (handled automatically in ``hpc/run_supek_mp.pbs``).
   * **Supek (SMT=2 core binding):** Always specify ``:mpiprocs=<PPN>:ompthreads=<OMP_NT>`` in ``#PBS -l select=...`` (and ``-l place=scatter`` for multi-node jobs) together with ``mpiexec -n ${MPI_NP} --ppn ${PPN} --depth ${OMP_NT} --cpu-bind depth``.
   * **Padobran (Lmod & ``set -u``):** Wrap ``source /etc/profile`` and ``module load`` inside ``set +u ... set -u`` in strict bash scripts.
   * **Recommended layouts:** Hybrid MPI × OpenMP (``32×4`` on a 128-core Supek node, ``16×4`` on 64 Padobran cores) for implicit :doc:`Mumps`; pure MPI (``OMP_NUM_THREADS=1``) for explicit :doc:`MPIDiagonal` + :doc:`ExplicitBathe`.
   * **Serial-to-parallel migration guide:** See ``hpc/LLM_MIGRATION_GUIDE_HPC_PARALLEL.md`` (not publicly available).
