.. include:: sub.txt

====================
PlasticFrame Element
====================

.. _PlasticFrame:

.. note::

   **Xara feature.** ``PlasticFrame`` is a damage-plasticity concentrated-hinge two-node frame element developed in `Xara <https://xara.dev/>`_ (by C. M. Perez and F. C. Filippou, based on Do Ngoc 2017 and Cohen 2022). In OpenSees-GRIT / OpenSeesPy, see :doc:`beamWithHinges`, :doc:`ForceFrame3d`, and :doc:`ASDCoupledHinge3D` for concentrated-plasticity and coupled axial-flexural hinge modeling.

Formulation Overview
--------------------

``PlasticFrame`` models a two-node beam-column element with offset rigid-plastic springs at the ends governed by a stress-resultant :math:`N\text{--}M_z\text{--}M_y` interaction yield surface with kinematic/isotropic hardening and optional energy-based cyclic damage degradation (for steel collapse simulations).

The :math:`N\text{--}M_z\text{--}M_y` interaction surface is given in polynomial form:

.. math::

   f(n, m_z, m_y) = \sum_i d_i \, n^{a_i} \, m_z^{b_i} \, m_y^{c_i}

where :math:`n = N/N_p`, :math:`m_z = M_z/M_{pz}`, and :math:`m_y = M_y/M_{py}`, and each row of the coefficient array ``GPYSC`` specifies :math:`[d_i,\; a_i,\; b_i,\; c_i]`. For example:

.. math::

   \text{GPYSC} = \begin{bmatrix}
   1   & 2 & 0 & 0 \\
   1   & 0 & 2 & 0 \\
   3.5 & 2 & 2 & 0 \\
   3   & 0 & 2 & 2 \\
   -1  & 0 & 0 & 0
   \end{bmatrix}
   \quad\Longrightarrow\quad
   f(n, m_z, m_y) = n^2 + m_z^2 + 3.5\, n^2 m_z^2 + 3\, m_z^2 m_y^2 - 1

References
----------

* Do Ngoc, T. (2017). "Damage Assessment and Collapse Simulations of Structures under Extreme Loading Conditions." Ph.D. Dissertation, University of California, Berkeley. https://escholarship.org/uc/item/3sn707kd
* Cohen, J. E. D. (2022). "A Flexible Framework for the Damage-Based Modeling of Frame Elements With Applications to Steel Structures." Ph.D. Dissertation, University of California, Berkeley.

.. seealso::

   :doc:`beamWithHinges`, :doc:`ASDCoupledHinge3D`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`
