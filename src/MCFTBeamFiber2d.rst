.. include:: sub.txt

==========================
MCFTBeamFiber2d nDMaterial
==========================

This command constructs a reinforced concrete material for 2D fiber sections with shear (``MCFTBeamFiber2d``). Concrete is a rotating-crack material in the spirit of the Modified Compression Field Theory, and the transverse reinforcement (stirrups) is smeared in the fiber. The transverse normal stress is condensed out in every fiber (:math:`\sigma_{22} = 0`, including the stirrups), so the stirrups can yield and the transverse strain is part of the solution. It is used in the :doc:`ndfiber` section with a shear-flexible element such as ``timoshenkoBeamColumn``.

.. important::

   This material is part of the branch ``mcft-beam-fiber`` of the fork `mgrubisic/OpenSees-Master <https://github.com/mgrubisic/OpenSees-Master/tree/mcft-beam-fiber>`__. It is **not** included in the released ``openseespy`` or ``openseespy-grit`` wheels.

.. function:: nDMaterial('MCFTBeamFiber2d', matTag, fc, epsc0, Ec, ft, rhoy, Ey, fyy, by, <'-epscu', epscu>, <'-fcres', fcres>, <'-epsft', epsft>, <'-rhox', rhox, Ex, fyx, bx>, <'-softening', type>, <'-noSoftening'>, <'-dowel', Gd, taud>, <'-dowelAxial'>, <'-dowelSoft', gams, ratio>, <'-dowelCyclic', chi>, <'-crackSlip', lag, Cs>, <'-rho', rho>)
   :noindex:

   =====================================   ===========================================================================
   ``matTag`` |int|                        unique nDMaterial tag
   ``fc`` |float|                          concrete compressive strength (the sign is ignored)
   ``epsc0`` |float|                       strain at compressive strength (the sign is ignored); ``Ec*epsc0 >= fc`` is required
   ``Ec`` |float|                          initial modulus of concrete
   ``ft`` |float|                          tensile strength of concrete
   ``rhoy`` |float|                        transverse reinforcement ratio; ``0`` for no stirrups
   ``Ey, fyy, by`` |float|                 modulus, yield strength and hardening ratio of the transverse reinforcement
   ``epscu`` |float|                       strain at the end of linear compression softening (optional, default ``2.5*epsc0``)
   ``fcres`` |float|                       residual compressive strength as a ratio of ``fc`` (optional, default ``0.1``)
   ``epsft`` |float|                       decay strain of exponential tension softening (optional, default ``10*ft/Ec``)
   ``rhox, Ex, fyx, bx`` |float|           ratio, modulus, yield strength and hardening ratio of smeared longitudinal reinforcement (optional, default none)
   ``type`` |int|                          compression softening due to transverse tensile strain, see below (optional, default ``1``)
   ``'-noSoftening'`` |str|                the same as ``'-softening', 0``
   ``Gd, taud`` |float|                    stiffness and strength of dowel action, as shear stress over the fiber area (optional, default none)
   ``'-dowelAxial'`` |str|                 multiply the dowel strength by :math:`\sqrt{1 - (f_{sx}/f_{yx})^2}`; needs ``'-dowel'`` and ``'-rhox'``
   ``gams, ratio`` |float|                 decay shear strain and residual ratio of the dowel strength after splitting; needs ``'-dowel'`` and ``Gd*gams > (1 - ratio)*taud``
   ``chi`` |float|                         cyclic dowel law with pinching: stress at zero slip on reloading, relative to the stress at the largest previous slip (``0 <= chi <= 1``); needs ``'-dowel'``
   ``lag, Cs`` |float|                     crack slip: rotation lag in degrees (``0 < lag <= 22.5``) and factor in the softening expression (``0 < Cs <= 1``; ``Cs < 1`` needs ``type`` 2 or 3)
   ``rho`` |float|                         mass density (optional, default ``0``)
   =====================================   ===========================================================================

Compression softening
---------------------

The compressive strength is reduced by the factor :math:`\beta`, which depends on the principal tensile strain :math:`\varepsilon_1` and the principal compressive strain :math:`\varepsilon_2`:

* ``0``: none;
* ``1``: :math:`\beta = 1/(0.8 + 0.34\,\varepsilon_1/\varepsilon_{c0}) \le 1` (Vecchio and Collins, 1986);
* ``2``: :math:`\beta = 1/(1 + 0.35\,C_s\,(r - 0.28)^{0.8})` with :math:`r = \varepsilon_1/|\varepsilon_2| \le 400` (Vecchio and Collins, 1993); :math:`C_s = 1` without ``'-crackSlip'``;
* ``3``: as type 2, but :math:`r` is the ratio of the largest tensile to the largest compressive principal strain reached so far.

.. warning::

   Types 1 and 2 use the current transverse strain. Strength is therefore regained when that strain is reduced, and **closed strain cycles can generate energy**. Type 3 removes this energy generation (checked without ``'-crackSlip'``). It does not by itself make the response in later cycles independent of the mesh, see the notes below. While the principal strains grow, types 2 and 3 are the same. The drawback of type 3 is that the strength also remains reduced for compression across a crack that has closed.

Dowel action and crack slip
---------------------------

Dowel action is an elastic-plastic relation between shear stress and shear strain, added to the concrete shear stress. With ``'-dowelSoft'`` the strength is

.. math::

   \tau_d \left[ r_d + (1 - r_d)\, e^{-\kappa/\gamma_s} \right]

where :math:`\kappa` is the accumulated plastic shear strain, :math:`r_d` is ``ratio`` and :math:`\gamma_s` is ``gams``. The parameters depend on the element length, because slip equals shear strain times the length over which it is smeared.

Without ``'-dowelCyclic'`` the stress reverses to the full strength of the opposite direction at once, and slip in either direction weakens both. Tests on dowels do not show the immediate reversal; for bars close to a thin cover, however, the direction towards the cover was weaker (Vintzeleou and Tassios, 1987). With ``'-dowelCyclic'`` the stress is an elastic increment confined between two bounds:

* each direction has its own envelope, which is the monotonic law above with the plastic slip of that direction only;
* reloading follows a straight line from ``chi`` times :math:`\tau_m` at zero slip to the point :math:`(\gamma_m, \tau_m)` of the largest previous slip in the same direction;
* the bound of one direction vanishes at the residual slip of the other direction.

The response to monotonic loading is the same with and without the option. Closed cycles do not generate energy as long as the axial stress of the bar is constant.

.. note::

   For the reversed and repeated dowel tests in Moradi et al. (2012), which include tests by Vintzeleou and Tassios (1987), ``chi`` = 0.08 was obtained from two specimens and compared with the others, without changing it. The area of the largest loop was 73 and 79 % of the measured one. The residual slip had a mean error of 17 % of the largest slip, somewhat more than the 15 % aimed at. In all these tests the unloading stiffness was roughly 5 to 10 times :math:`E_s I \lambda^3`, a common estimate for dowels (beam on elastic foundation), so ``Gd`` should not be taken from that expression without checking. The tests reached slips of 2.5 mm (reversed) and 4 mm (repeated). Strength loss with the number of cycles at constant slip is not modeled.

With ``'-crackSlip'`` the direction of the principal stresses follows that of the principal strains with a constant lag, as in the Disturbed Stress Field Model (Vecchio, 2000), but in a continuous form.

Response
--------

``eleResponse(eleTag, 'section', secNum, 'fiber', y, z, 'state')`` (without ``secNum`` for ``zeroLengthSection``) returns 19 values:

   ===========   ===========================================================================
   Index         Quantity
   ===========   ===========================================================================
   0, 1, 2       strains :math:`\varepsilon_{11}`, :math:`\varepsilon_{22}`, :math:`\gamma_{12}`
   3, 4          principal concrete strains (net of crack slip)
   5, 6          principal concrete stresses
   7             direction of the principal strains (radians)
   8, 9          stresses of the smeared longitudinal and transverse reinforcement
   10, 11        largest principal tensile and compressive strain reached so far
   12            softening factor :math:`\beta`
   13            dowel shear stress
   14            direction of the principal stresses (radians)
   15            slip strain
   16            accumulated plastic shear strain of the dowel
   17, 18        largest dowel slip strain in the positive and negative direction (only with ``'-dowelCyclic'``)
   ===========   ===========================================================================

Example
-------

Units are kN and m.

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 2, '-ndf', 3)
   ops.node(1, 0.0, 0.0)
   ops.node(2, 0.1, 0.0)
   ops.fix(1, 1, 1, 1)

   ops.nDMaterial('MCFTBeamFiber2d', 1, 39.0e3, 0.0021, 31.0e6, 2.6e3,
                  0.0025, 200.0e6, 550.0e3, 0.01,
                  '-epscu', 0.006, '-softening', 3)
   # longitudinal bars: smeared in the fibers of the bar layers
   ops.nDMaterial('MCFTBeamFiber2d', 2, 39.0e3, 0.0021, 31.0e6, 2.6e3,
                  0.0025, 200.0e6, 550.0e3, 0.01,
                  '-epscu', 0.006, '-softening', 3,
                  '-rhox', 0.05, 200.0e6, 550.0e3, 0.01)

   ops.section('NDFiber', 1)
   ops.patch('rect', 1, 10, 1, -0.12, -0.15, 0.12, 0.15)
   ops.patch('rect', 2, 1, 1, -0.16, -0.15, -0.12, 0.15)
   ops.patch('rect', 2, 1, 1, 0.12, -0.15, 0.16, 0.15)

   ops.beamIntegration('Legendre', 1, 1, 1)
   ops.geomTransf('Linear', 1)
   ops.element('timoshenkoBeamColumn', 1, 1, 2, 1, 1)

.. note::

   #. The response has two components, the axial and the shear stress (``BeamFiber2d`` type).
   #. Stresses are in the units of ``fc``; all moduli and strengths must be consistent.
   #. ``epscu`` and ``epsft`` should follow from the fracture energy and the length of the element, otherwise the results depend on the mesh. This does not regularize shear softening.
   #. Concrete has no plastic strain and unloads along the secant to the origin. Residual deformations come from the reinforcement only.
   #. Rupture of the stirrups, buckling of the longitudinal bars and strain-rate effects are not modeled. Check the transverse strain (index 1 of ``state``) against the rupture strain of the stirrups.
   #. ``sendSelf``/``recvSelf`` are supported, including ``database`` ``save``/``restore``.
   #. ``'-crackSlip'`` has been verified numerically, but results with it depended strongly on the mesh. It is experimental and not recommended.
   #. The material has been compared with tests up to the first displacement peak. The response in later cycles and residual displacements are **not** validated, and with ``'-dowelSoft'`` they depended on the mesh in the cases tested, with softening types 2 and 3. ``'-dowelCyclic'`` did not remove this dependence. The law has no loss of strength in repeated cycles of the same amplitude (about 25 % after five cycles in the tests of Vintzeleou and Tassios, 1987), no catenary action and no fracture of the bar, so slips of the order of the bar diameter are outside its range.

.. seealso::

   :doc:`FSAM`, :doc:`BeamFiber`, :doc:`J2BeamFiber`, :doc:`MultiSurfCrack2D`

**References**

* Vecchio, F.J. and Collins, M.P. (1986). The modified compression-field theory for reinforced concrete elements subjected to shear. *ACI Journal*, 83(2), 219-231.
* Vecchio, F.J. and Collins, M.P. (1993). Compression response of cracked reinforced concrete. *Journal of Structural Engineering*, 119(12), 3590-3610.
* Vecchio, F.J. (2000). Disturbed stress field model for reinforced concrete: formulation. *Journal of Structural Engineering*, 126(9), 1070-1077.
* Vintzeleou, E.N. and Tassios, T.P. (1987). Behavior of dowels under cyclic deformations. *ACI Structural Journal*, 84(1), 18-30.
* Moradi, A.R., Soltani, M. and Tasnimi, A.A. (2012). A simplified constitutive model for dowel action across RC cracks. *Journal of Advanced Concrete Technology*, 10(8), 264-277.
