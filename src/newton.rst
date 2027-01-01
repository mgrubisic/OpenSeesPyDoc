.. include:: sub.txt

==================
 Newton Algorithm
==================

.. function:: algorithm('Newton',secant=False,initial=False,initialThenCurrent=False,factorOnce=False)
   :noindex:

   Create a Newton-Raphson algorithm. The Newton-Raphson method is the most widely used and most robust method for solving nonlinear algebraic equations.

   ================================   =============================================================
   ``secant`` |bool|                  Flag to indicate to use secant stiffness. (optional)
   ``initial`` |bool|                 Flag to indicate to use initial stiffness. (optional)
   ``initialThenCurrent`` |bool|      Flag to indicate to use initial stiffness
                                      on first step, then use current stiffness
                                      for subsequent steps. (optional)
   ``factorOnce`` |bool|              Flag (or ``'-factorOnce'``) to factor the system matrix only
                                      once and reuse the factorization (optional; PR `#1748 <https://github.com/OpenSees/OpenSees/pull/1748>`__).
   ================================   =============================================================

.. note::

   String flag syntax is also supported, including ``'-initial'``, ``'-initialThenCurrent'``, ``'-secant'``, ``'-factorOnce'``, and ``'-hall', iFactor, cFactor`` (Hall tangent combining ``iFactor`` times the initial tangent and ``cFactor`` times the current tangent; defaults ``0.1`` and ``0.9``).
