.. include:: sub.txt

========================
Spherical Transformation
========================

.. _Spherical:

.. note::

   **Xara feature.** The ``Spherical`` transformation is available in `Xara <https://xara.dev/>`_ (introduced in Xara 0.1.33) to enforce strain objectivity in geometrically exact 3D frame elements (:doc:`ExactFrame3d`). In OpenSees-GRIT, :doc:`ExactFrame3d` handles finite :math:`SO(3)` kinematics internally and accepts any standard 3D :doc:`geomTransf` for its initial reference triad.

Theory
------

For two nodes with orientation tensors :math:`\boldsymbol{\Lambda}_I, \boldsymbol{\Lambda}_J \in \mathrm{SO}(3)`, the ``Spherical`` transformation uses spherical linear interpolation (SLERP) along the geodesic on :math:`\mathrm{SO}(3)`:

.. math::

   \operatorname{SLERP}\left(\boldsymbol{\Lambda}_I, \boldsymbol{\Lambda}_J, \xi\right)
   = \boldsymbol{\Lambda}_I \exp\!\left(\frac{\xi}{L} \log\!\left(\boldsymbol{\Lambda}_I^{\mathsf{T}} \boldsymbol{\Lambda}_J\right)\right)

For an :math:`n`-noded element, the two reference node indices are selected as

.. math::

   I = \left\lfloor \frac{n+1}{2} \right\rfloor, \qquad J = \left\lfloor \frac{n+2}{2} \right\rfloor

With :math:`\mathbf{t} = \operatorname{Log}\!\left(\boldsymbol{\Lambda}_I^{\mathsf{T}} \boldsymbol{\Lambda}_J\right)`, the intermediate reference frame is

.. math::

   \boldsymbol{R} = \boldsymbol{\Lambda}_I \operatorname{Exp}\!\left(\frac{1}{2}\mathbf{t}\right)

References
----------

* Jelenić, G., and Crisfield, M. A. (1999). "Geometrically exact 3D beam theory: implementation of a strain-invariant finite element for statics and dynamics." *Computer Methods in Applied Mechanics and Engineering*, 171(1–2), 141–171. https://doi.org/10.1016/S0045-7825(98)00249-7
* Perez, C. M., and Filippou, F. C. (2024). "On nonlinear geometric transformations of finite elements." *International Journal for Numerical Methods in Engineering*, 125(17), e7506. https://doi.org/10.1002/nme.7506

.. seealso::

   :doc:`ExactFrame3d`, :doc:`CorotationalBattini`, :doc:`Corotational02`
