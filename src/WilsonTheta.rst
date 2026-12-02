.. include:: sub.txt

========================
 WilsonTheta Integrator
========================

.. function:: integrator('WilsonTheta', theta)
   :noindex:

   =================   ===========================================================================
   ``theta`` |float|   :math:`\theta` factor, the extension of the time step, :math:`\theta \ge 1`
   =================   ===========================================================================

Discussion
^^^^^^^^^^

This command is used to construct a Wilson-:math:`\theta` integrator, for a transient analysis. The Wilson-:math:`\theta` method is an extension of the linear acceleration method: the acceleration is assumed to vary linearly over an extended interval :math:`\theta \Delta t`, equilibrium is enforced at time :math:`t + \theta \Delta t`, and the response at :math:`t + \Delta t` is then interpolated from that at :math:`t + \theta \Delta t`.

With :math:`\tau = \theta \Delta t`, the velocities and accelerations at :math:`t + \tau` are

.. math::

   \ddot U_{t+\tau} = \frac{6}{\tau^2} \left( U_{t+\tau} - U_t \right) - \frac{6}{\tau} \dot U_t - 2 \ddot U_t

   \dot U_{t+\tau} = \frac{3}{\tau} \left( U_{t+\tau} - U_t \right) - 2 \dot U_t - \frac{\tau}{2} \ddot U_t

so the effective stiffness is

.. math::

   K^* = K_t + \frac{3}{\theta \Delta t} C + \frac{6}{\theta^2 \Delta t^2} M

.. note::

   #. :math:`\theta = 1` gives the linear acceleration method.
   #. The method is unconditionally stable for linear problems when :math:`\theta \ge 1.37`. A value of 1.4 is commonly used.
   #. The method introduces numerical damping, and overshoots in the first steps. Methods such as :doc:`HHT <hht>` and :doc:`GeneralizedAlpha <generalizedAlpha>` are generally preferred.
   #. It is the :doc:`Collocation` method with :math:`\beta = 1/6` and :math:`\gamma = 1/2`.

Example
^^^^^^^

The following example creates a WilsonTheta integrator with :math:`\theta` = **1.4**.

.. code-block:: python

   ops.integrator('WilsonTheta', 1.4)

Code Developed by: **fmk**
