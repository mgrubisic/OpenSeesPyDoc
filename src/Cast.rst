.. include:: sub.txt

===================
 CastFuse Material
===================

.. function:: uniaxialMaterial('Cast', matTag, n, bo, h, fy, E, L, b, Ro, cR1, cR2, a1, a2, a3, a4)
   :noindex:

   This command is used to construct a material for the hysteretic response of a cast steel yielding fuse (CSF) for concentrically braced frames. ``'CastFuse'`` is another name of the same material.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``n`` |int|                           Number of yield fingers of the CSF-brace
   ``bo`` |float|                        Width of an individual yielding finger at its base of the CSF-brace
   ``h`` |float|                         Thickness of an individual yielding finger
   ``fy`` |float|                        Yield strength of the steel material of the yielding finger
   ``E`` |float|                         Modulus of elasticity of the steel material of the yielding finger
   ``L`` |float|                         Height of an individual yielding finger
   ``b`` |float|                         Strain hardening ratio
   ``Ro`` |float|                        Parameter that controls the Bauschinger effect.
                                         Recommended Values for $Ro=between 10 to 30
   ``cR1`` |float|                       Parameter that controls the Bauschinger effect.
                                         Recommended Value cR1=0.925
   ``cR2`` |float|                       Parameter that controls the Bauschinger effect.
                                         Recommended Value cR2=0.150
   ``a1`` |float|                        isotropic hardening parameter, increase of
                                         compression yield envelope as proportion of yield
					 strength after a plastic deformation of a2*(Pp/Kp)
   ``a2`` |float|                        isotropic hardening parameter (see explanation under a1)
   ``a3`` |float|                        isotropic hardening parameter, increase of tension
                                         yield envelope as proportion of yield strength
					 after a plastic deformation of a4*(Pp/Kp)
   ``a4`` |float|                        isotropic hardening parameter (see explanation under a3)
   ===================================   ===========================================================================

.. note::

   All four isotropic hardening parameters ``a1`` to ``a4`` are required; the command fails without them.

Gray et al. (2010) showed that the monotonic backbone curve of a CSF-brace with known properties (``n``, ``bo``, ``h``, ``L``, ``fy``, ``E``) after yielding can be expressed as a close-form solution that is given by,
:math:`P = P_p/\cos(2d/L)`, in which :math:`d` is the axial deformation of the brace at increment :math:`i` and :math:`P_p` is the yield strength of the CSF-brace and is given by the following expression

:math:`P_p = nb_oh^2f_y/4L`

The elastic stiffness of the CSF-brace is given by,

:math:`K_p = nb_oEh^3/6L^3`

Example
^^^^^^^

Brace tested by Gray et al. at the University of Toronto, in kN and mm: 10 yielding fingers, 250 mm wide at the base, 34 mm thick and 250 mm high.

.. code-block:: python

   ops.uniaxialMaterial('Cast', 1, 10, 250.0, 34.0, 0.365, 200.0, 250.0, 0.0, 19.0, 0.925, 0.15, 0.02, 0.70, 0.02, 0.70)

.. figure:: /_static/CastFuse/ExperimentalData-CastFuse.png
   :align: center
   :width: 60%

   Simulated and measured response of the brace (figure of the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/material/uniaxialMaterials/CastFuse.html>`__)

Code developed by: Dimitrios G. Lignos (McGill University).

**References**

* Gray, M.G., Christopoulos, C. and Packer, J.A. (2010). Cast steel yielding fuse for concentrically braced frames. *9th U.S. National and 10th Canadian Conference on Earthquake Engineering*, Toronto, Paper 595.
* Gray, M.G., Christopoulos, C., Packer, J.A. and Lignos, D.G. (2012). Development, validation and modeling of the new cast steel yielding brace system. *ASCE Structures Congress*, Chicago.

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/CastFuse_Material>`_
