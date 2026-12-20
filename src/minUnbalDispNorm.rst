.. include:: sub.txt

======================================
 Minimum Unbalanced Displacement Norm
======================================

.. function:: integrator('MinUnbalDispNorm', dlambda1, <Jd=1>, <minLambda=dlambda1>, <maxLambda=dlambda1>, <'-det' | '-detCumulative'>)
   :noindex:

   Create a ``MinUnbalDispNorm`` static continuation integrator (Chan, 1988).

   ==============================   ===========================================================================
   ``dlambda1`` |float|             First load increment (pseudo-time step) at the first iteration in the next invocation of ``analyze``.
   ``Jd`` |int|                     Factor relating first load increment at subsequent load steps (optional, default = ``1``).
   ``minLambda`` |float|            Minimum allowed load increment magnitude (optional, default = ``dlambda1``).
   ``maxLambda`` |float|            Maximum allowed load increment magnitude (optional, default = ``dlambda1``).
   ``'-det'`` |str|                 Optional (alias ``'-determinant'``): classic OpenSees determinant sign check (non-cumulative; requires a solver providing ``getDeterminant()``, such as :doc:`UmfPack02` with ``'-det'``).
   ``'-detCumulative'`` |str|       Optional (alias ``'-determinantCumulative'``): cumulative Clarke-Hancock determinant sign-tracking rule (``TrackSign``, ported from `OpenSees/xara <https://xara.dev>`__). Preserves the reversed predictor sign across consecutive post-buckling / snap-through steps whenever :math:`\det(\mathbf{K}_T)` remains negative, flipping sign only when :math:`\det(\mathbf{K}_T)` crosses zero.
   ==============================   ===========================================================================

.. note::

   * By default (when neither ``'-det'`` nor ``'-detCumulative'`` is passed), the predictor sign follows the sign of the previous converged step's accumulated :math:`\Delta \lambda`.
   * For snap-through and snap-back problems, pair ``'-detCumulative'`` with ``system('UmfPack02', '-det')`` (or another solver supporting ``getDeterminant()``).
   * ``MinUnbalDispNorm`` is registered in ``FEM_ObjectBrokerAllClasses`` and serializes its sign-tracking state in ``sendSelf``/``recvSelf``.

Example
^^^^^^^

.. code-block:: python

   ops.system('UmfPack02', '-det')
   ops.integrator('MinUnbalDispNorm', 0.5, 4, 0.05, 1.0, '-detCumulative')
