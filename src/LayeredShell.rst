.. include:: sub.txt

==============
 LayeredShell
==============

.. function:: section('LayeredShell', sectionTag, nLayers, *mats)
   :noindex:

   This command creates a multi-layer fiber-discretized shell section that integrates a material response through the shell thickness :math:`z \in [-h/2, h/2]` (commonly used for reinforced concrete slabs and walls combining concrete and smeared rebar layers).

   ================================   ===========================================================================
   ``sectionTag`` |int|               unique tag among sections
   ``nLayers`` |int|                  total number of layers through the thickness
   ``mats`` |list|                    alternating material tags and layer thicknesses: ``mat1, thk1, mat2, thk2, ..., matN, thkN``
   ================================   ===========================================================================

Formulation
-----------

Under the Reissner-Mindlin kinematic assumption, the in-plane strain and transverse shear strain at depth :math:`z` from the mid-surface are

.. math::

   \epsilon_{\alpha\beta}(z) = \bar{\epsilon}_{\alpha\beta} - z\,\kappa_{\alpha\beta}, \qquad
   \epsilon_{\alpha 3} = \frac{1}{2}\gamma_\alpha

Each layer material enforces the plane-stress condition :math:`\sigma_{33} = 0`, and through-thickness numerical integration yields the membrane forces :math:`p_{\alpha\beta} = \int \sigma_{\alpha\beta}\,\mathrm{d}z`, bending moments :math:`m_{\alpha\beta} = \int z\,\sigma_{\alpha\beta}\,\mathrm{d}z`, and transverse shear forces :math:`q_\alpha = \int \sigma_{\alpha 3}\,\mathrm{d}z`.

.. note::

   In `Xara <https://xara.dev/>`_, this section is also documented under the name ``ShellFiber``.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   # 4-layer section: outer concrete, two rebar layers, inner concrete
   ops.section('LayeredShell', 1, 4, 1, 0.05, 2, 0.002, 2, 0.002, 1, 0.05)

References
----------

* Lu, X., Lu, X. Z., Guan, H., and Ye, L. P. (2013). "Collapse simulation of reinforced concrete high-rise building induced by extreme earthquakes." *Earthquake Engineering & Structural Dynamics*, 42(5), 705–723.
