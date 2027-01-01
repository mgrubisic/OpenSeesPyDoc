.. include:: sub.txt

=========================
 RaphsonNewton Algorithm
=========================

.. function:: algorithm('RaphsonNewton',iterate='current',increment='current',factorOnce=False)
   :noindex:

   Create a RaphsonNewton algorithm which uses Raphson accelerator.

   ================================   =============================================================
   ``iterate`` |str|                  Tangent to iterate on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-iterate', tangIter``)
   ``increment`` |str|                Tangent to increment on,
                                      ``'current'``, ``'initial'``, ``'noTangent'`` (optional; also ``'-increment', tangIncr``)
   ``factorOnce`` |bool|              Flag (or ``'-factorOnce'``) to factor the system matrix only once (optional; PR `#1748 <https://github.com/OpenSees/OpenSees/pull/1748>`__).
   ================================   =============================================================
