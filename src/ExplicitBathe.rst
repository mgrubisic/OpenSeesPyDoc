.. include:: sub.txt

==========================
 ExplicitBathe Integrator
==========================

.. note::

   **Availability in OpenSeesPy (``mgrubisic/OpenSees-Master`` / ``openseespy-grit`` > 3.8.6):**
   In version 3.8.6, ``ExplicitBathe`` was registered only in the Tcl interpreter.
   In ``mgrubisic/OpenSees-Master`` (upstream PR `#1880 <https://github.com/OpenSees/OpenSees/pull/1880>`__),
   ``ExplicitBathe`` is registered in the Python interpreter with full support for all
   four call signatures (including the numeric ``flag`` argument and ``'-lnvd'``), and
   per-step ``max acceleration`` debug output has been removed.

.. function:: integrator('ExplicitBathe', p, flag, '-lnvd', alphaLnvd)
   :noindex:

   =====================   ============================================================================================================================================================================================================================================================
   ``p`` |float|           damping parameter, :math:`0 < p < 1`, typically 0.54
   ``flag`` |int|          if 1, compute the critical time step (optional: default = 0)
   ``alphaLnvd`` |float|   local non-viscous damping coefficient, :math:`0 \le \alpha < 1`, for pseudo-static analysis: the acceleration at each equation is reduced by :math:`\alpha \left| a \right|` in the direction of the velocity (optional: default = 0, i.e. no local damping)
   =====================   ============================================================================================================================================================================================================================================================

Discussion
^^^^^^^^^^

This command is used to construct an ExplicitBathe integrator [Noh2013]_, for a transient analysis. It is a two-step explicit integration scheme with built-in numerical damping. The method performs two sub-steps per time step:

1. First step: :math:`t \rightarrow t + p\Delta t`
2. Second step: :math:`t + p\Delta t \rightarrow t + \Delta t`

The integration coefficients are computed from the damping parameter p:

.. math::

   q_1 = \frac{1 - 2p}{2p(1-p)}

   q_2 = 0.5 - p \cdot q_1

   q_0 = -q_1 - q_2 + 0.5

The method offers enhanced stability compared to standard central difference, with a critical time step approximately twice as large. The parameter p controls numerical damping, with higher values providing more damping but reduced accuracy.

.. note::

   #. The method is second order accurate and explicit. Use it with the LinearAlgorithm algorithm.
   #. Only the mass matrix is assembled; no tangent stiffness matrix is required.
   #. The critical time step is approximately twice that of the central difference method.
   #. For stability, :math:`\Delta t \leq \frac{2}{\omega_{max}}`.
   #. Typical values of :math:`p` are 0.54 to 0.95, for optimal numerical damping.
   #. The **-lnvd** local damping is the "simple" law of the :doc:`ExplicitDifferenceStatic` integrator.

Example
^^^^^^^

The following example creates an ExplicitBathe integrator with :math:`p` = **0.54**,
with optional critical time-step computation (``flag = 1``) and local non-viscous damping
(``'-lnvd'``), and shows how it pairs with :doc:`MPIDiagonal` in parallel OpenSeesPy-MP:

.. code-block:: python

   # Basic form
   ops.integrator('ExplicitBathe', 0.54)

   # With critical time-step check (flag = 1)
   ops.integrator('ExplicitBathe', 0.54, 1)

   # With local non-viscous damping (-lnvd)
   ops.integrator('ExplicitBathe', 0.54, '-lnvd', 0.05)

   # Full form (flag = 1 and -lnvd)
   ops.integrator('ExplicitBathe', 0.54, 1, '-lnvd', 0.05)

   # Typical parallel explicit setup (OpenSeesPy-MP)
   ops.constraints('Transformation')
   ops.numberer('ParallelRCM')
   ops.system('MPIDiagonal')
   ops.algorithm('Linear')
   ops.integrator('ExplicitBathe', 0.54)
   ops.analysis('Transient')

.. [Noh2013] Noh, G., & Bathe, K.J. (2013). "An explicit time integration scheme for the analysis of wave propagations." Computers & Structures, 129, 178-193.

Code Developed by: **José A. Abell**
