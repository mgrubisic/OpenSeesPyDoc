.. include:: sub.txt

==========================
 GS4 Transient Integrator
==========================

.. function:: integrator('GS4', gamma, beta, <alphaF>, <alphaM>, <'-form', formFlag>, <'-init', initFlag>)
   :noindex:

   Constructs a ``GS4`` (Generalized Single-Step Single-Solve / Generalized Newmark) implicit transient integrator object, ported from `OpenSees/xara <https://github.com/OpenSees/xara>`__. It unifies classical second-order time-stepping schemes (Newmark, HHT-:math:`\alpha`, Generalized-:math:`\alpha`, WBZ-:math:`\alpha`) with selectable primary unknown (displacement, velocity, or acceleration) and predictor initialization, plus DDM response sensitivity and ``sendSelf``/``recvSelf`` support.

   =========================================   ===========================================================================
   ``gamma`` |float|                           Newmark / GS4 :math:`\gamma` parameter
   ``beta`` |float|                            Newmark / GS4 :math:`\beta` parameter
   ``alphaF`` |float|                          weight for internal/damping forces and external loads at :math:`t + \alpha_f \Delta t` (optional, default = ``1.0``; also accepted via ``'-alphaF', alphaF`` or ``'-alpha', alphaF``)
   ``alphaM`` |float|                          weight for inertial forces at :math:`t + \alpha_m \Delta t` (optional, default = ``1.0``; also accepted via ``'-alphaM', alphaM``)
   ``'-form', formFlag`` |str|                 primary unknown solved at each Newton iteration (optional, default = ``'D'``):

                                               * ``'D'`` (or ``'U'``): displacement increment :math:`\Delta \mathbf{u}`
                                               * ``'V'``: velocity increment :math:`\Delta \mathbf{v}`
                                               * ``'A'``: acceleration increment :math:`\Delta \mathbf{a}`
   ``'-init', initFlag`` |str|                 predictor initialization at the start of each step (optional, default = ``'D'``):

                                               * ``'D'``: zero displacement increment predictor (:math:`\mathbf{u}_{n+1}^{(0)} = \mathbf{u}_n`)
                                               * ``'V'``: zero velocity increment predictor (:math:`\mathbf{v}_{n+1}^{(0)} = \mathbf{v}_n`)
                                               * ``'A'``: zero acceleration increment predictor (:math:`\mathbf{a}_{n+1}^{(0)} = \mathbf{a}_n`)
   =========================================   ===========================================================================

Common Special Cases
^^^^^^^^^^^^^^^^^^^^

* **Average Acceleration (Newmark):** ``gamma = 0.5``, ``beta = 0.25``, ``alphaF = 1.0``, ``alphaM = 1.0``
* **Linear Acceleration (Newmark):** ``gamma = 0.5``, ``beta = 1.0 / 6.0``, ``alphaF = 1.0``, ``alphaM = 1.0``
* **HHT-:math:`\alpha`:** ``alphaM = 1.0``, ``alphaF = alpha`` (typically ``0.67 <= alpha <= 1.0``), ``gamma = 1.5 - alpha``, ``beta = 0.25 * (2.0 - alpha)**2``
* **Generalized-:math:`\alpha` (Chung & Hulbert):** given spectral radius :math:`\rho_\infty \in [0, 1]`, set :math:`\alpha_m = (2 - \rho_\infty) / (1 + \rho_\infty)` (or OpenSees convention ``alphaM``, ``alphaF`` with :math:`\gamma = 0.5 + \alpha_m - \alpha_f`, :math:`\beta = 0.25\,(1 + \alpha_m - \alpha_f)^2`)

.. note::

   * At ``commit()``, ``GS4`` updates the domain to the converged state :math:`(\mathbf{u}_{n+1}, \mathbf{v}_{n+1}, \mathbf{a}_{n+1})` and advances the domain time to :math:`t_n + \Delta t` before committing.
   * DDM response sensitivity is supported in displacement form (``'-form', 'D'``).
   * ``GS4`` implements ``sendSelf``/``recvSelf`` and is registered in ``FEM_ObjectBrokerAllClasses``.

Example
^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # Average acceleration solved in velocity form
   ops.integrator('GS4', 0.5, 0.25, '-form', 'V', '-init', 'D')

   # Generalized-alpha parameterization (alphaM=0.8, alphaF=0.7)
   alphaM, alphaF = 0.8, 0.7
   gamma = 0.5 + alphaM - alphaF
   beta = 0.25 * (1.0 + alphaM - alphaF) ** 2
   ops.integrator('GS4', gamma, beta, alphaF, alphaM)

Code Ported from: `OpenSees/xara <https://xara.dev>`__ (Claudio M. Perez) into ``mgrubisic/OpenSees-Master``.
