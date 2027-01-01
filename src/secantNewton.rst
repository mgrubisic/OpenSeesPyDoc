.. include:: sub.txt

========================
 SecantNewton Algorithm
========================

.. function:: algorithm('SecantNewton',iterate='current',increment='current',maxDim=3,<'-numTerms', numTerms>,<'-cutOut', R1, R2>,<'-factorOnce'>)
   :noindex:

   Create a SecantNewton algorithm which uses a one-, two-, or three-term secant update (default two-term) to accelerate the convergence of ModifiedNewton.

   The default "cut-out" values recommended by Crisfield (``R1=3.5``, ``R2=0.3``) are used unless overridden with ``'-cutOut'``.

   ================================   =============================================================
   ``iterate`` |str|                  Tangent to iterate on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-iterate', tangIter``)
   ``increment`` |str|                Tangent to increment on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-increment', tangIncr``)
   ``maxDim`` |int|                   Max number of iterations until
                                      the tangent is reformed and
                                      the acceleration restarts (optional; also ``'-maxDim', maxDim``)
   ``'-numTerms', numTerms`` |int|    Number of terms in the secant update: ``1``, ``2`` (default), or ``3`` (optional; PR `#1183 <https://github.com/OpenSees/OpenSees/pull/1183>`__)
   ``'-cutOut', R1, R2`` |float|      Upper and lower cut-out bounds on acceleration factors (optional; defaults ``R1=3.5``, ``R2=0.3``)
   ``'-factorOnce'`` |str|            Factor the system matrix only once (optional; PR `#1748 <https://github.com/OpenSees/OpenSees/pull/1748>`__)
   ================================   =============================================================
