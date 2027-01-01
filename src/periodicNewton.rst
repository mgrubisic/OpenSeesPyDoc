.. include:: sub.txt

==========================
 PeriodicNewton Algorithm
==========================

.. function:: algorithm('PeriodicNewton',iterate='current',increment='current',maxDim=3,factorOnce=False)
   :noindex:

   Create a PeriodicNewton algorithm using periodic accelerator.

   ================================   =============================================================
   ``iterate`` |str|                  Tangent to iterate on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-iterate', tangIter``)
   ``increment`` |str|                Tangent to increment on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-increment', tangIncr``)
   ``maxDim`` |int|                   Max number of iterations until
                                      the tangent is reformed and
                                      the acceleration restarts (optional; also ``'-maxDim', maxDim``)
   ``factorOnce`` |bool|              Flag (or ``'-factorOnce'``) to factor the system matrix only once (optional; PR `#1748 <https://github.com/OpenSees/OpenSees/pull/1748>`__).
   ================================   =============================================================
