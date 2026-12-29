.. include:: sub.txt

==========================
MCFTBeamFiber2d nDMaterial
==========================

This command constructs a reinforced concrete material for 2D fiber sections with shear (``MCFTBeamFiber2d``). Concrete is a rotating-crack material that follows the Modified Compression Field Theory (MCFT, Vecchio and Collins, 1986) when the options of the section `Complete MCFT`_ are used, and the transverse reinforcement (stirrups) is smeared in the fiber. The transverse normal stress is condensed out in every fiber (:math:`\sigma_{22} = 0`, including the stirrups), so the stirrups can yield and the transverse strain is part of the solution. It is used in the :doc:`ndfiber` section with a shear-flexible element such as ``timoshenkoBeamColumn``.

.. important::

   This material is under development for the OpenSees-GRIT build. It is **not** included in the released ``openseespy`` or ``openseespy-grit`` wheels.

.. function:: nDMaterial('MCFTBeamFiber2d', matTag, fc, epsc0, Ec, ft, rhoy, Ey, fyy, by, <'-epscu', epscu>, <'-fcres', fcres>, <'-epsft', epsft>, <'-rhox', rhox, Ex, fyx, bx>, <'-softening', type>, <'-noSoftening'>, <'-dowel', Gd, taud>, <'-dowelAxial'>, <'-dowelSoft', gams, ratio>, <'-dowelCyclic', chi>, <'-barCatenary', lam>, <'-barFracture', gfr>, <'-barInteraction'>, <'-barSupport', tauw>, <'-crackSlip', lag, Cs>, <'-tensionStiffening', c>, <'-crackCheck', vc, ax, ay, cl>, <'-crackBars', rhoc, Exc, fyc>, <'-rho', rho>)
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
   ``lam`` |float|                         catenary action: distance between the two plastic hinges of the bar, relative to the length over which the slip is smeared (``lam > 0``); needs ``'-rhox'``
   ``gfr`` |float|                         shear strain at which the longitudinal bar fractures (``gfr > 0``); needs ``'-rhox'``
   ``'-barInteraction'`` |str|             joint yielding of axial force and dowel action with associated flow, see below; needs ``'-dowel'`` and ``'-rhox'``, replaces ``'-dowelAxial'``, and cannot be used with ``'-dowelCyclic'``
   ``tauw`` |float|                        strength of a yielding support (stirrup) of the longitudinal bar, as shear stress over the fiber area (``tauw > 0``), see below; needs ``'-barInteraction'`` and ``'-barCatenary'``
   ``lag, Cs`` |float|                     crack slip: rotation lag in degrees (``0 < lag <= 22.5``) and factor in the softening expression (``0 < Cs <= 1``; ``Cs < 1`` needs ``type`` 2 or 3)
   ``c`` |float|                           average tension between cracks, :math:`f_t/(1 + \sqrt{c\,\varepsilon_1})` (``c > 0``; 200 or 500), see below (optional, default none)
   ``vc, ax, ay`` |float|                  check of the tension across a crack: largest shear stress on a closed crack and crack spacing parameters in x and y (all ``> 0``), see below
   ``cl`` |int|                            crack check: ``0`` limit from the stirrups only, ``1`` also from the longitudinal steel, ``2`` also with the compressive stress on the crack surface (the 1986 theory)
   ``rhoc, Exc, fyc`` |float|              ratio, modulus and yield strength of the longitudinal bars that cross the crack at the fiber (all ``> 0``); used by the crack check only, they carry no force; needs ``cl`` 1 or 2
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

.. note::

   Set ``taud`` and ``'-dowelSoft'`` for each bar layer according to the direction in which its bars push. Bars pushing towards a thin cover can split it off, so their strength is limited by splitting and drops afterwards. Bars pushing into the core can reach a strength of about :math:`1.3 d^2 \sqrt{f_c f_y}` per bar (Vintzeleou and Tassios, 1987). Anchored bars perpendicular to the crack showed no drop; a 14 mm bar crossing the crack at 45° lost about 20 % up to a slip of 0.4 diameters and then recovered (Pejatović and Muttoni, 2022). Treat the core value as an upper bound for thick bars that are not confined by stirrups: in the same tests, which had no stirrups, two 18 mm bars with a side cover of 40 mm reached roughly 25 % less (the yield strength is not reported there and was assumed as 420 to 500 MPa). The direction reverses when the member moves back, which constant parameters do not represent. In the frames analyzed this choice changed the first displacement peak by up to about 40 % and decided whether some columns failed in the first stroke, so both limits should be checked.

Without ``'-dowelCyclic'`` the stress reverses to the full strength of the opposite direction at once, and slip in either direction weakens both. Tests on dowels do not show the immediate reversal; for bars close to a thin cover, however, the direction towards the cover was weaker (Vintzeleou and Tassios, 1987). With ``'-dowelCyclic'`` the stress is an elastic increment confined between two bounds:

* each direction has its own envelope, which is the monotonic law above with the plastic slip of that direction only;
* reloading follows a straight line from ``chi`` times :math:`\tau_m` at zero slip to the point :math:`(\gamma_m, \tau_m)` of the largest previous slip in the same direction;
* the bound of one direction vanishes at the residual slip of the other direction.

The response to monotonic loading is the same with and without the option. Closed cycles do not generate energy as long as the axial stress of the bar is constant.

.. note::

   For the reversed and repeated dowel tests in Moradi et al. (2012), which include tests by Vintzeleou and Tassios (1987), ``chi`` = 0.08 was obtained from two specimens and compared with the others, without changing it. The area of the largest loop was 73 and 79 % of the measured one. The residual slip had a mean error of 17 % of the largest slip, somewhat more than the 15 % aimed at. In all these tests the unloading stiffness was roughly 5 to 10 times :math:`E_s I \lambda^3`, a common estimate for dowels (beam on elastic foundation), so ``Gd`` should not be taken from that expression without checking. The tests reached slips of 2.5 mm (reversed) and 4 mm (repeated). Strength loss with the number of cycles at constant slip is not modeled.

Catenary action and bar fracture
--------------------------------

With ``'-barCatenary'`` a bar that crosses a sliding crack is treated as inclined between two plastic hinges at the distance :math:`L`. For the slip :math:`s = \gamma_{12} L_e`, where :math:`L_e` is the length over which the slip is smeared, and :math:`\lambda = L/L_e` (``lam``):

.. math::

   \varepsilon_{sx} = \varepsilon_{11} + \sqrt{\lambda^2 + \gamma_{12}^2} - \lambda, \qquad
   \sigma_{11} \mathrel{+}= \rho_x f_{sx}, \qquad
   \sigma_{12} \mathrel{+}= \rho_x f_{sx} \frac{\gamma_{12}}{\sqrt{\lambda^2 + \gamma_{12}^2}}

There is one bar with one force, and the stresses are work-conjugate to the strains. Dowel action is a separate term; with ``'-dowelAxial'`` it vanishes as the bar yields.

With ``'-barInteraction'`` the axial stress :math:`f_{sx}` (less the back stress :math:`\alpha` of the kinematic hardening) and the dowel stress :math:`\tau` share one yield surface,

.. math::

   \left(\frac{f_{sx} - \alpha}{f_{yx}}\right)^2 + \left(\frac{\tau}{\tau_d}\right)^2 = 1

with associated plastic flow, and :math:`\tau_d` softens as given by ``'-dowelSoft'``. ``'-dowelAxial'`` uses the same expression for the strength, but the axial stress is then independent of the dowel: with ``'-barCatenary'`` the bar yields axially at a small slip, dowel action vanishes, and the shear force drops before the inclination of the bar can replace it. With associated flow the axial force develops gradually with the slip and there is no such drop. The option has no parameters. The difference between the two laws depends on the dowel strength. In the members analyzed with a strength limited by cover splitting (8 to 39 % of that of a bar in the core) the first displacement peaks were nearly the same; with the strength of a bar in the core the peak of a column failing in shear was about 9 % smaller. For pure tension and for pure slip without ``'-barCatenary'`` both laws are the same.

With ``'-barFracture'`` the bar is lost for good once :math:`|\gamma_{12}| \ge` ``gfr``: its axial, dowel and catenary forces are zero from the next step on, in compression too. If the elongation per hinge at fracture is :math:`\delta`, then ``gfr`` :math:`= \sqrt{(L + 2\delta)^2 - L^2}/L_e`. ``'-barCatenary'`` and ``'-barFracture'`` can be used separately.

With ``'-barSupport'`` the bar is not held rigidly but by a stirrup that yields. This describes a bar that pushes against the cover: after the cover has split, the bar bends in two plastic hinges and is held by the next stirrup only, which limits its force. The slip is split in series, :math:`\gamma_{12} = \gamma_b + \gamma_w`. Only :math:`\gamma_b` acts on the bar (dowel and catenary action, joint yielding, fracture), so it replaces :math:`\gamma_{12}` in the expressions above, and :math:`\gamma_w` is the plastic displacement of the stirrup, a rigid-plastic slider with

.. math::

   \left| \tau + \rho_x f_{sx} \frac{\gamma_b}{\sqrt{\lambda^2 + \gamma_b^2}} \right| \le \tau_w

The support dissipates :math:`\tau_w |\dot\gamma_w| \ge 0`. The limit is the same in both directions. If :math:`n` bars of area :math:`A_b` share a stirrup of force :math:`A_{sw} f_{yw}`, then :math:`\tau_w = A_{sw} f_{yw}/(n A_b)` for :math:`\rho_x` = 1. A consistent dowel strength for hinges at the distance :math:`L` is :math:`\tau_d = 2 M_p/(L A_b)` with :math:`M_p = d^3 f_y/6`, without ``'-dowelSoft'``.

.. note::

   Both parameters depend on the element length and must be given for each bar layer. For a bar in the core, :math:`L = 2 d \sqrt{f_y/(3 c f_c)}` with ``c`` = 5 and :math:`\delta` = 3 mm (8 mm bars) follow Sørensen et al. (2017). For an anchored 20 mm bar perpendicular to the crack (Pejatović and Muttoni, 2024) :math:`\delta = 0.375 d` gives fracture at a slip 13 % smaller than measured (2.2 bar diameters), and :math:`\delta` = 3 mm at one 48 % smaller; the catenary force at fracture was on average 39 % too high in five tests. When the crack opens at the same time the bar breaks earlier. A bar that pushes against a thin cover is held only by the stirrups; its hinge distance is longer and has to be estimated separately, see ``'-barSupport'``. The fracture limit can decide whether a structure survives, so its influence should be checked.

With ``'-crackSlip'`` the direction of the principal stresses follows that of the principal strains with a constant lag, as in the Disturbed Stress Field Model (Vecchio, 2000), but in a continuous form.

Tension between cracks
----------------------

Bond with the reinforcement keeps the concrete between cracks in tension. With ``'-tensionStiffening'`` the principal tension after cracking is

.. math::

   \sigma_1 = \max\left( \frac{f_t}{1 + \sqrt{c\,\varepsilon_1}},\; f_t\, e^{-(\varepsilon_1 - f_t/E_c)/\varepsilon_{ft}} \right)

The first term is the average tension of the MCFT, and the second is the softening of the crack itself (``epsft``). The larger of the two is used, so the stress is continuous at cracking. The coefficient ``c`` has no units:

* 200: Vecchio and Collins (1986), from panels of 890 x 890 x 70 mm;
* 500: Collins and Mitchell (1987), for larger elements;
* :math:`3.6 \cdot 0.6\, m` with :math:`1/m = \sum 4 \rho_i |\cos(\theta - \alpha_i)|/d_{b,i}` (:math:`m` in mm): depends on the amount and diameter of the reinforcement (Bentz model, as given in Wong et al., 2013). The value must be calculated for an estimated direction, because the material keeps ``c`` constant.

The average tension exists only near reinforcement. A common estimate is a distance of 7.5 bar diameters (Wong et al., 2013); use a material without the option for concrete farther away. Unloading and reloading follow the secant to the origin.

.. warning::

   Use ``'-tensionStiffening'`` together with ``'-crackCheck'``. Without the check, the average tension is added to reinforcement that already yields at the crack, and the strength of elements governed by yielding is overestimated (by 16 to 23 % for five of the panels described below).

Crack check
-----------

With ``'-crackCheck'`` the principal tension of cracked concrete is limited to what the reinforcement and the shear on the crack can transmit. :math:`\theta` is the angle between the principal tension and the x axis. :math:`X` and :math:`Y` are the reserves of the longitudinal and transverse reinforcement up to yielding: the ratio times the difference between the yield stress (with hardening) and the present stress. The largest shear stress without compression on the crack is

.. math::

   v_{ci} = \frac{v_c}{1 + \varepsilon_1 / (\cos\theta/a_x + \sin\theta/a_y)}

* ``cl`` = 0: :math:`\sigma_1 \le Y + v_{ci} \cos\theta/\sin\theta`;
* ``cl`` = 1: also :math:`\sigma_1 \le X + v_{ci} \sin\theta/\cos\theta` and :math:`\sigma_1 \le X \cos^2\theta + Y \sin^2\theta` (Bentz, 2000);
* ``cl`` = 2: as 1, but a compressive stress :math:`f_{ci}` on the crack surface may increase the shear, as in the original theory (Vecchio and Collins, 1986, Eq. 28), with :math:`v_{ci,max} = v_{ci}/0.18`:

.. math::

   v = 0.18\, v_{ci,max} + 1.64 f_{ci} - 0.82 \frac{f_{ci}^2}{v_{ci,max}}

The limit is then the largest :math:`\sigma_1` for which some :math:`f_{ci} \ge 0` satisfies equilibrium on the crack. It has a closed form and needs no iteration.

In MPa and mm, :math:`v_c = 0.18\sqrt{f_c}/0.31` and :math:`a_i = 24 s_i/(0.31 (a + 16))`, with the crack spacing :math:`s_i` and the aggregate size :math:`a`. ``vc`` must be given in the units of ``fc``.

:math:`X` follows from ``'-rhox'``. In the usual fiber section the longitudinal bars are in separate fibers, so a concrete fiber has :math:`X = 0`, and with ``cl`` 1 or 2 it would lose its tension. Give such fibers the bars that cross the crack with ``'-crackBars'``. Their strain is that of the fiber, they are elastic-perfectly plastic, and they add neither stress nor stiffness. After ``'-barFracture'`` the longitudinal reserve is zero.

The limit is introduced linearly while the largest tensile strain grows from :math:`f_t/E_c` to twice that value. It reduces the secant stiffness in tension permanently: tension that was lost, for example because the bars yielded at the crack, is not regained on unloading or when the direction of the principal stress changes.

.. note::

   The check was derived for the average tension between cracks. Without ``'-tensionStiffening'``, when ``epsft`` follows from the fracture energy, the tension is transmitted by the crack itself and the check is a deliberately severe assumption.

Complete MCFT
-------------

The constitutive relations and the crack equilibrium of the 1986 theory are obtained with

.. code-block:: python

   # MPa and mm; s1, s2: crack spacings controlled by the x and y reinforcement, a: aggregate size
   vc = 0.18*fc**0.5/0.31
   ax, ay = (24.0*s/(0.31*(a + 16.0)) for s in (s1, s2))
   ops.nDMaterial('MCFTBeamFiber2d', 1, fc, epsc0, 2.0*fc/epsc0, 0.33*fc**0.5, rhoy, Es, fyy, 1e-4,
                  '-softening', 1, '-epsft', 1e-6, '-tensionStiffening', 200.0,
                  '-crackCheck', vc, ax, ay, 2, '-crackBars', rhox, Es, fyx)

With ``Ec*epsc0`` = ``2*fc`` the compression curve is the parabola of the theory, and the very small ``epsft`` removes the softening branch. For a panel with smeared reinforcement in both directions, use ``'-rhox'`` in place of ``'-crackBars'``.

The following is **not** part of the 1986 theory: the condition :math:`\sigma_{22} = 0` in each fiber, the behavior in unloading and reloading, the permanent effect of the crack check, the softening branch, ``'-crackBars'``, the linear introduction of the limit, the descending branch after ``epsc0``, softening types 2 and 3, and all options for dowel action, catenary action and crack slip. Tension stiffening in the original theory applies to elements with distributed reinforcement in both directions.

.. note::

   The implementation was compared with the panels of Vecchio and Collins (1986). For PV20 it reproduces the published calculation (their Table 2) over the whole loading: the strength is 4.52 MPa, against 4.55 MPa in the table and 4.26 MPa in the test. For 17 panels (``c`` = 500, softening type 1) the calculated strength was on average 0.95 of the measured one, with a mean absolute error of 8 %. Softening type 1 and ``c`` = 200 were derived from these panels, so this is not an independent validation. The panels are loaded monotonically; the cyclic behavior was verified numerically only.

Response
--------

``eleResponse(eleTag, 'section', secNum, 'fiber', y, z, 'state')`` (without ``secNum`` for ``zeroLengthSection``) returns 21 values:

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
   19            1 if the longitudinal bar has fractured, otherwise 0
   20            plastic slip strain of the yielding support (only with ``'-barSupport'``)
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
   #. The material has been compared with tests up to the first displacement peak. The response in later cycles and residual displacements are **not** validated, and with ``'-dowelSoft'`` they depended on the mesh in the cases tested, with softening types 2 and 3. ``'-dowelCyclic'`` did not remove this dependence. The law has no loss of strength in repeated cycles of the same amplitude (about 25 % after five cycles in the tests of Vintzeleou and Tassios, 1987), and, without ``'-barCatenary'`` and ``'-barFracture'``, no catenary action and no fracture of the bar, so slips of the order of the bar diameter are then outside its range.
   #. With ``'-barFracture'``, the slip at the critical section, and so the fracture of the bar, depended on the mesh in the column test and in the frames analyzed. The first displacement peak was much less sensitive, except close to failure, where one case survived on one mesh and failed on a finer one. The fracture limit does not depend on the strain rate or on the axial force.
   #. ``'-barSupport'``: with a rigid support, the measured crack length and ``taud`` from :math:`2 M_p/L`, the force at a slip of 10 mm was 0.97 to 1.46 times the measured one in the ten groups of tests of Autrup et al. (2023) on bars pushing against the cover; at 4 mm the scatter was much larger. The limit set by the stirrup itself has been verified numerically but **not** validated. The support has unlimited ductility, and the smeared stirrups of the same fiber are a separate part of the model: if they yield as well, the strength of the stirrup is counted twice. ``tauw`` should then be reduced, or the result taken as an upper bound of the force.

.. seealso::

   :doc:`FSAM`, :doc:`BeamFiber`, :doc:`J2BeamFiber`, :doc:`MultiSurfCrack2D`

**References**

* Vecchio, F.J. and Collins, M.P. (1986). The modified compression-field theory for reinforced concrete elements subjected to shear. *ACI Journal*, 83(2), 219-231.
* Vecchio, F.J. and Collins, M.P. (1993). Compression response of cracked reinforced concrete. *Journal of Structural Engineering*, 119(12), 3590-3610.
* Vecchio, F.J. (2000). Disturbed stress field model for reinforced concrete: formulation. *Journal of Structural Engineering*, 126(9), 1070-1077.
* Collins, M.P. and Mitchell, D. (1987). *Prestressed concrete basics*. Canadian Prestressed Concrete Institute, Ottawa.
* Bentz, E.C. (2000). *Sectional analysis of reinforced concrete members*. PhD thesis, University of Toronto.
* Wong, P.S., Vecchio, F.J. and Trommels, H. (2013). *VecTor2 & FormWorks user's manual*, 2nd edition. University of Toronto.
* Vintzeleou, E.N. and Tassios, T.P. (1987). Behavior of dowels under cyclic deformations. *ACI Structural Journal*, 84(1), 18-30.
* Sørensen, J.H., Hoang, L.C., Olesen, J.F. and Fischer, G. (2017). Testing and modeling dowel and catenary action in rebars crossing shear joints in RC. *Engineering Structures*, 145, 234-245.
* Pejatović, M. and Muttoni, A. (2024). Experimental investigation of dowel action in reinforcing bars using refined measurements. *Structural Concrete*, 25, 2732-2758.
* Autrup, F., Jørgensen, H.B. and Hoang, L.C. (2023). Dowel action of the tensile reinforcement in RC beams without shear reinforcement: Novel experimental investigation and mechanical modelling. *Engineering Structures*, 279, 115471.
* Moradi, A.R., Soltani, M. and Tasnimi, A.A. (2012). A simplified constitutive model for dowel action across RC cracks. *Journal of Advanced Concrete Technology*, 10(8), 264-277.

Code Developed by: Marin Grubišić (UNIOS, GrAFOS & GRIT Engineering, Osijek, Croatia).
