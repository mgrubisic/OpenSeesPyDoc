.. include:: sub.txt

=====================
QuasiNewton Algorithm
=====================

.. _QuasiNewton:

.. note::

   **Xara unified interface.** In `Xara <https://xara.dev/>`_, ``algorithm("QuasiNewton", ...)`` provides a unified interface over the accelerated modified-Newton family (``accelerator='krylov' | 'secant' | 'raphson' | 'periodic'``). In standard OpenSees / OpenSeesPy, each accelerator is invoked directly by its specific name: :doc:`krylovNewton`, :doc:`secantNewton`, :doc:`raphsonNewton`, or :doc:`periodicNewton`.

Quasi-Newton algorithms accelerate the convergence of Modified Newton while mitigating tangent inconsistency with minimal matrix-factorization overhead.

Xara Python syntax:

.. code-block:: python

   model.algorithm(
       "QuasiNewton",
       iterate="current",      # 'current', 'initial', or 'noTangent'
       increment="current",    # 'current', 'initial', or 'noTangent'
       maxDim=3,               # max subspace dimension before tangent reform / restart
       accelerator="raphson",  # 'raphson', 'krylov', 'secant', etc.
   )

References
----------

* Crisfield, M. A. (1991). *Non-linear Finite Element Analysis of Solids and Structures*, Vol. 1, Wiley.
* Carlson, N. N., and Miller, K. (1998). "Design and Application of a 1D GWMFE Code." *SIAM Journal on Scientific Computing*, 19(3), 728–765.
* Scott, M. H., and Fenves, G. L. (2010). "A Krylov Subspace Accelerated Newton Algorithm: Application to Dynamic Progressive Collapse Simulation of Frames." *Journal of Structural Engineering*, 136(5), 473–480.

.. seealso::

   :doc:`krylovNewton`, :doc:`secantNewton`, :doc:`raphsonNewton`, :doc:`periodicNewton`, :doc:`bfgs`, :doc:`broyden`
