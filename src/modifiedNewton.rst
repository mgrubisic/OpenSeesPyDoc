.. include:: sub.txt

===========================
 Modified Newton Algorithm
===========================

.. function:: algorithm('ModifiedNewton',secant=False,initial=False,factorOnce=False)
   :noindex:

   Create a ModifiedNewton algorithm. The difference to Newton is that the tangent at the initial guess is used in the iterations, instead of the current tangent.

   ================================   =============================================================
   ``secant`` |bool|                  Flag to indicate to use secant stiffness. (optional)
   ``initial`` |bool|                 Flag to indicate to use initial stiffness. (optional)
   ``factorOnce`` |bool|              Flag (or ``'-factorOnce'``) to factor the system matrix only
                                      once and reuse the factorization (optional; PR `#1193 <https://github.com/OpenSees/OpenSees/pull/1193>`__).
   ================================   =============================================================

.. note::

   String flag syntax is also supported, including ``'-initial'``, ``'-secant'``, ``'-factorOnce'``, and ``'-hall', iFactor, cFactor`` (Hall tangent combining initial and current tangents; defaults ``0.1`` and ``0.9``).
