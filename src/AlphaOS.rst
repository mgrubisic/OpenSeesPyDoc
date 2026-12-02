.. include:: sub.txt

============================================
 AlphaOS and AlphaOSGeneralized Integrators
============================================

.. function:: integrator('AlphaOS', alpha, beta, gamma, '-updateElemDisp')
              integrator('AlphaOSGeneralized', rhoInf, '-updateElemDisp')
              integrator('AlphaOSGeneralized', alphaI, alphaF, beta, gamma, '-updateElemDisp')
   :noindex:

   =========================   =============================================================================================================================================================
   ``alpha`` |float|           :math:`\alpha` factor, as for :doc:`HHT <hht>`, :math:`\frac{2}{3} \le \alpha \le 1`
   ``beta`` |float|            :math:`\beta` factor (AlphaOS: optional, default = :math:`\frac{(2 - \alpha)^2}{4}`)
   ``gamma`` |float|           :math:`\gamma` factor (AlphaOS: optional, default = :math:`\frac{3}{2} - \alpha`)
   ``rhoInf`` |float|          the spectral radius :math:`\rho_\infty` at an infinite time step, :math:`0 \le \rho_\infty \le 1`; it sets the other parameters, as for :doc:`HHTGeneralized`
   ``alphaI`` |float|          :math:`\alpha_I` factor, applied to the inertia forces
   ``alphaF`` |float|          :math:`\alpha_F` factor, applied to the damping and internal forces
   ``-updateElemDisp`` |str|   update the element displacements at the end of each step, i.e. at time :math:`t + \Delta t`, before the domain is committed (optional)
   =========================   =============================================================================================================================================================

Discussion
^^^^^^^^^^

These commands are used to construct :math:`\alpha`-Operator-Splitting (:math:`\alpha`-OS) integrators, for a transient analysis. Operator-splitting methods combine an explicit predictor with an implicit corrector: the displacements at :math:`t + \Delta t` are predicted explicitly, the internal forces are evaluated once at the predicted displacements, and the linear part of the response, using the initial (or a known) stiffness, is integrated implicitly with the :doc:`HHT <hht>` (or :doc:`HHTGeneralized`) scheme. No iteration on the nonlinear internal forces is needed in a step, while the method stays unconditionally stable for structures whose stiffness softens.

This makes the methods well suited to hybrid simulation, where part of the structure is tested physically, its tangent stiffness is not known, and iterations on it are not possible.

.. note::

   #. Use them with the LinearAlgorithm algorithm.
   #. The :math:`\alpha` parameters correspond to :math:`1 + \alpha_{HHT}` of the papers.
   #. :math:`\beta` and :math:`\gamma` must be given together.
   #. The **AlphaOS_TP** and **AlphaOSGeneralized_TP** integrators take the same arguments. They use the HHT form of the momentum equation based on the trapezoidal rule.

Example
^^^^^^^

The following example creates an AlphaOS integrator with an :math:`\alpha` of **0.9**, and the default :math:`\beta` and :math:`\gamma`.

.. code-block:: python

   ops.algorithm('Linear')
   ops.integrator('AlphaOS', 0.9)

Code Developed by: **Andreas Schellenberg**
