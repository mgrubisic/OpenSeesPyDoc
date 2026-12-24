.. include:: sub.txt

==========================
 ExplicitBathe Integrator
==========================

.. note::

   **Availability in OpenSeesPy**

   In version 3.8.6, ``ExplicitBathe`` was registered only in the Tcl interpreter.
   In ``mgrubisic/OpenSees-Master`` and ``openseespy-grit`` 3.8.7.1 (upstream PR `#1880 <https://github.com/OpenSees/OpenSees/pull/1880>`__),
   ``ExplicitBathe`` is registered in the Python interpreter with full support for all
   four call signatures (including the numeric ``flag`` argument and ``'-lnvd'``), and
   per-step ``max acceleration`` debug output has been removed.

   In 3.8.7.1 give ``flag`` as an integer (``0`` or ``1``); a float such as ``1.0`` raises an error.

.. function:: integrator('ExplicitBathe', p, flag, '-lnvd', alphaLnvd)
   :noindex:

   =====================   ============================================================================================================================================================================================================================================================
   ``p`` |float|           sub-step parameter, :math:`0 < p < 1`, typically 0.54; use :math:`p \ge 0.5` (see Discussion)
   ``flag`` |int|          if 1, compute and print the critical time step; the time step used is not changed (optional: default = 0)
   ``alphaLnvd`` |float|   local non-viscous damping coefficient, :math:`0 \le \alpha < 1`, for pseudo-static analysis: the acceleration at each equation is reduced by :math:`\alpha \left| a \right|` in the direction of the velocity (optional: default = 0, i.e. no local damping)
   =====================   ============================================================================================================================================================================================================================================================

Discussion
^^^^^^^^^^

This command is used to construct an ExplicitBathe integrator [Noh2013]_, for a transient analysis. It is a two-step explicit integration scheme with built-in numerical damping. The method performs two sub-steps per time step:

1. First step: :math:`t \rightarrow t + p\Delta t`
2. Second step: :math:`t + p\Delta t \rightarrow t + \Delta t`

The integration coefficients are computed from the parameter :math:`p`:

.. math::

   q_1 = \frac{1 - 2p}{2p(1-p)}

   q_2 = 0.5 - p \cdot q_1

   q_0 = -q_1 - q_2 + 0.5

The parameter :math:`p` controls both the stability limit and the numerical damping. For an undamped linear system the stability limit is approximately

.. math::

   \Delta t_{cr} \approx \frac{2}{p \, \omega_{max}}, \qquad 0.5 \le p < 1

while for the central difference method it is :math:`2/\omega_{max}`:

=============   ===========================================   ==============================================================
:math:`p`       :math:`\omega_{max} \Delta t_{cr}`            numerical damping
=============   ===========================================   ==============================================================
0.50            4.0                                           none
0.54            3.7                                           small at low frequencies, strong near the stability limit
0.65            3.5                                           close to the largest at low frequencies
0.80            2.5                                           moderate
0.95            2.1                                           very small
=============   ===========================================   ==============================================================

The formula is on the safe side for :math:`p` around 0.6 to 0.7, where the actual limit in the table is higher.

For :math:`p < 0.5` the undamped response grows at any time step, although such values are accepted.

.. note::

   #. The method is second order accurate and explicit. Use it with the LinearAlgorithm algorithm.
   #. Only the mass matrix is assembled; no tangent stiffness matrix is required.
   #. With :math:`p = 0.54` the critical time step is almost twice that of the central difference method, but each step has two sub-steps, so the cost per step is also about twice as large.
   #. The recommended value is :math:`p` = 0.54.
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
