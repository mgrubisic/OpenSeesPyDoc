.. include:: sub.txt

==================
 ReinforcingSteel
==================

.. function:: uniaxialMaterial('ReinforcingSteel', matTag, fy, fu, Es, Esh, eps_sh, eps_ult, <'-GABuck', lsr, beta, r, gamma>, <'-DMBuck', lsr, <alpha>>, <'-CMFatigue', Cf, alpha, Cd>, <'-IsoHard', <a1, <limit>>>, <'-MPCurveParams', R1, R2, R3>)
   :noindex:

   This command constructs a ``ReinforcingSteel`` uniaxial material object for reinforcing bars in reinforced concrete fiber sections. It formulates the monotonic backbone and Menegotto-Pinto cyclic rules in natural (true) stress-strain space (Chang & Mander, 1994; Dodd & Restrepo-Posada, 1995; Kunnath et al., 2009) and optionally models inelastic bar buckling (Gomes & Appleton, 1997; Dhakal & Maekawa, 2002), Coffin-Manson low-cycle fatigue and cyclic strength degradation (Brown & Kunnath, 2004), and isotropic hardening via a diminishing yield plateau.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``fy`` |float|                        Yield stress in tension (:math:`f_y > 0`)
   ``fu`` |float|                        Ultimate engineering stress in tension (:math:`f_u \ge f_y`)
   ``Es`` |float|                        Initial elastic tangent (:math:`E_s > 0`)
   ``Esh`` |float|                       Tangent at initial strain hardening (:math:`0 \le E_{sh} < E_s`)
   ``eps_sh`` |float|                    Engineering strain at onset of strain hardening (:math:`\varepsilon_{sh} \ge f_y/E_s`)
   ``eps_ult`` |float|                   Engineering strain at peak stress (:math:`\varepsilon_u > \varepsilon_{sh}`)
   ``'-GABuck'`` |str|                   Buckling model based on Gomes and Appleton (1997) (mutually exclusive with ``'-DMBuck'``)
   ``lsr`` |float|                       Slenderness ratio :math:`L/D` (:math:`\ge 0`; ``0`` disables buckling)
   ``beta`` |float|                      Amplification factor for the buckled stress-strain curve (:math:`\beta > 0`, typically ``1.0``)
   ``r`` |float|                         Buckling reduction interpolation factor in :math:`[0.0, 1.0]`:

                                         ``r = 0.0``: full Gomes-Appleton buckling (no reduction of buckling effect)

                                         ``r = 1.0``: no buckling (recovers unbuckled response)

                                         ``0.0 < r < 1.0``: linear interpolation between buckled (``r = 0``) and unbuckled (``r = 1``) curves
   ``gamma`` |float|                     Buckling reference-stress factor :math:`\gamma \ge 0` (typically ``0.5``)
   ``'-DMBuck'`` |str|                   Buckling model based on Dhakal and Maekawa (2002) (mutually exclusive with ``'-GABuck'``)
   ``lsr`` |float|                       Slenderness ratio :math:`L/D` (:math:`\ge 0`; ``0`` disables buckling)
   ``alpha`` |float|                     Adjustment constant in :math:`[0.75, 1.0]` (optional; default ``1.0``).
                                         Use ``0.75`` for elastic-perfectly-plastic steel and ``1.0`` for linear hardening.
   ``'-CMFatigue'`` |str|                Coffin-Manson low-cycle fatigue and cyclic strength degradation
   ``Cf`` |float|                        Coffin-Manson ductility constant :math:`C_f \ge 0` (``0`` disables fatigue; typically ``0.26``)
   ``alpha`` |float|                     Coffin-Manson exponent :math:`\alpha > 0` when :math:`C_f > 0` (typically ``0.506``)
   ``Cd`` |float|                        Cyclic strength degradation constant :math:`C_d \ge 0` (``0`` disables pre-fracture
                                         degradation while keeping fracture; typically ``0.389``)
   ``'-IsoHard'`` |str|                  Isotropic hardening / diminishing yield plateau
   ``a1`` |float|                        Hardening constant :math:`a_1 \ge 0` (optional; default ``4.3``)
   ``limit`` |float|                     Minimum fraction of original yield plateau length remaining,
                                         :math:`0 < \text{limit} \le 1.0` (optional; default ``0.01``; ``1.0`` disables plateau reduction)
   ``'-MPCurveParams'`` |str|            Menegotto-Pinto cyclic curve transition parameters
   ``R1`` |float|                        Exponent :math:`R_1 \ge 0` (default ``0.333``)
   ``R2`` |float|                        Multiplier :math:`R_2 > 0` (default ``18.0``)
   ``R3`` |float|                        Slope factor :math:`R_3 \ge 0` (default ``4.0``)
   ===================================   ===========================================================================

.. note::

   This page describes the updated ``ReinforcingSteel``, which is under development. It is not in the released wheels. The source code is proposed for the official OpenSees in `pull request 1940 <https://github.com/OpenSees/OpenSees/pull/1940>`_. Results with ``'-GABuck'``, ``'-DMBuck'``, ``'-CMFatigue'`` and ``'-IsoHard'`` differ from the released versions, those with buckling considerably. See `Changes, limits and known limitations`_ below.

Examples
--------

.. code-block:: python

   import openseespy.opensees as ops

   # Ductile reinforcing steel, for example ASTM A706 Grade 60 (MPa)
   fy, fu, Es, Esh, eps_sh, eps_u = 420.0, 630.0, 200000.0, 8000.0, 0.010, 0.100

   # 1. Base natural-coordinate model (no buckling or fatigue)
   ops.uniaxialMaterial('ReinforcingSteel', 1, fy, fu, Es, Esh, eps_sh, eps_u)

   # 2. With Dhakal & Maekawa buckling (L/D = 10, default alpha = 1.0) and isotropic hardening
   ops.uniaxialMaterial('ReinforcingSteel', 2, fy, fu, Es, Esh, eps_sh, eps_u,
                        '-DMBuck', 10.0, '-IsoHard', 4.3, 0.05)

   # 3. With Gomes & Appleton buckling (L/D = 10, beta = 1.0, r = 0.3, gamma = 0.5)
   #    and Coffin-Manson low-cycle fatigue + strength degradation
   ops.uniaxialMaterial('ReinforcingSteel', 3, fy, fu, Es, Esh, eps_sh, eps_u,
                        '-GABuck', 10.0, 1.0, 0.3, 0.5,
                        '-CMFatigue', 0.26, 0.506, 0.389)

   # 4. Steel without a yield plateau (eps_sh = fy / Es, e.g. cold-worked / high-strength bar)
   ops.uniaxialMaterial('ReinforcingSteel', 4, 500.0, 600.0, 200000.0, 5000.0, 500.0/200000.0, 0.08)

Constitutive formulation
------------------------

Natural (true) stress-strain coordinates
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Engineering strain :math:`\varepsilon` and stress :math:`\sigma` are mapped internally to natural (logarithmic) strain :math:`\varepsilon'` and true (Cauchy) stress :math:`\sigma'` assuming constant plastic volume (Dodd & Restrepo-Posada, 1995; Kunnath et al., 2009):

.. math::

   \varepsilon' = \ln(1 + \varepsilon), \qquad
   \sigma' = \sigma\,(1 + \varepsilon) = \sigma\,e^{\varepsilon'}

At return to the structural solver, engineering stress and tangent stiffness are recovered from the buckled natural stress :math:`\sigma'_b`, its total derivative :math:`E'_b = d\sigma'_b/d\varepsilon'`, and the fatigue scale factor :math:`s_f(\varepsilon')`:

.. math::

   \sigma = \sigma'_b\,s_f\,e^{-\varepsilon'}, \qquad
   E_t = \frac{d\sigma}{d\varepsilon}
       = \Big[(E'_b - \sigma'_b)\,s_f + \sigma'_b\,\frac{ds_f}{d\varepsilon'}\Big]\,e^{-2\varepsilon'}

Because the backbone is symmetric in natural space (:math:`\sigma'(-\varepsilon') = -\sigma'(\varepsilon')`), the mapping :math:`\sigma = \sigma' e^{-\varepsilon'}` naturally reproduces the larger compressive engineering stress caused by cross-sectional expansion (Poisson effect) under large plastic strains (e.g., :math:`|\sigma(-4\%)| / \sigma(+4\%) \approx 1.094` for ductile reinforcing steel).

Monotonic backbone
^^^^^^^^^^^^^^^^^^

Let :math:`\varepsilon'_y = \ln(1 + f_y/E_s)`, :math:`f'_y = f_y(1 + f_y/E_s)`, :math:`E'_s = f'_y/\varepsilon'_y`, :math:`\varepsilon'_{sh} = \ln(1 + \varepsilon_{sh})`, :math:`f'_{sh} = f_y(1 + \varepsilon_{sh})`, :math:`\varepsilon'_u = \ln(1 + \varepsilon_u)`, and :math:`E'_{su} = f_u(1 + \varepsilon_u)`.

* **Elastic-to-yield plateau** (:math:`|\varepsilon'| \le \varepsilon'_{sh,a}`): smooth Richard-Abbott transition (exponent 10) from initial slope :math:`E'_s` to natural plateau slope :math:`E'_{yp} = (f'_{sh} - f'_y)/(\varepsilon'_{sh} - \varepsilon'_y)` (when :math:`\varepsilon_{sh} = f_y/E_s`, there is no plateau and the initial slope of the hardening curve is used instead). The yielding is therefore gradual: for the steel in the figures the stress is 392 MPa at :math:`f_y/E_s` and 419 MPa at a strain of 0.3%, for :math:`f_y = 420` MPa.
* **Quadratic transition** (:math:`\varepsilon'_{sh,a} < |\varepsilon'| < \varepsilon'_{sh,b}`): quadratic blend from the yield plateau to the strain-hardening curve. The hardening is added to the elastic-to-plateau curve, so that stress and tangent are continuous for any plateau length, also when hardening starts within the yield knee.
* **Strain hardening** (:math:`\varepsilon'_{sh,b} \le |\varepsilon'| \le \varepsilon'_u`): Chang & Mander (1994) power-law curve :math:`\sigma'_n` peaking at engineering stress :math:`f_u` at :math:`\varepsilon_u`. Its height above the line of the plateau, :math:`\sigma'_n - f'_y - E'_{yp}(\varepsilon' - \varepsilon'_y)`, is added to the elastic-to-plateau curve:

  .. math::

     \sigma'_n(\varepsilon') = f'_{sh} + (\varepsilon' - \varepsilon'_{sh})\,E'_{su}
     + (f'_{su} - f'_{sh})\!\left[1 - \left(\frac{\varepsilon'_u - \varepsilon'}{\varepsilon'_u - \varepsilon'_{sh}}\right)^p\right]

  with :math:`f'_{su} = E'_{su} - (\varepsilon'_u - \varepsilon'_{sh})E'_{su}` and :math:`p = E'_{sh}(\varepsilon'_u - \varepsilon'_{sh}) / (f'_{su} - f'_{sh})`, where :math:`E'_{sh} = E_{sh}(1 + \varepsilon_{sh})^2 + f'_{sh} - E'_{su}`. When :math:`p < 1` or :math:`f'_{su} \le f'_{sh}` (low ``Esh`` or elastic-perfectly-plastic ``fu = fy, Esh = 0``), a straight line in natural coordinates from the start of hardening to the peak is used, so with a low ``Esh`` the initial slope is larger than ``Esh``. When ``eps_sh == fy/Es`` (zero yield plateau), a smooth Richard-Abbott transition blends elastic loading directly into hardening.
* **Post-peak** (:math:`|\varepsilon'| > \varepsilon'_u`): constant natural tangent :math:`E'_{su}`. In tension the engineering stress stays close to :math:`f_u` (0.1% lower at a strain of 15% for the steel in the figures); in compression it continues to increase.

.. figure:: /_static/ReinforcingSteel/backbone_comparison.svg
   :align: center
   :width: 100%
   :alt: Monotonic tension and compression envelopes comparing ReinforcingSteel with SteelDRC, Steel4, and Steel02, and special edge-case steels

   Monotonic envelopes for ductile steel (:math:`f_y = 420\ \mathrm{MPa}`, :math:`f_u = 630\ \mathrm{MPa}`, :math:`E_s = 200\ \mathrm{GPa}`, :math:`E_{sh} = 8\ \mathrm{GPa}`, :math:`\varepsilon_{sh} = 1\%`, :math:`\varepsilon_u = 10\%`): (a) tension and compression comparison showing close agreement with ``SteelDRC`` and identical natural tension/compression asymmetry (:math:`1.094` at :math:`\pm 4\%`); (b) special cases: no yield plateau, low :math:`E_{sh}`, and elastic-perfectly-plastic steel. The inset shows the tangent at the start of hardening, which is continuous in the updated version and has a jump of 714 MPa in the original.

Cyclic Menegotto-Pinto rules and isotropic hardening
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Hysteretic unloading, reloading, and nested transition branches (up to 28 nested reversals, see `Limits, compatibility and tests`_) follow the Menegotto-Pinto equation connecting reversal point :math:`(\varepsilon'_a, \sigma'_a, E'_a)` to target point :math:`(\varepsilon'_b, \sigma'_b, E'_b)` with secant slope :math:`E'_{\mathrm{sec}} = (\sigma'_b - \sigma'_a)/(\varepsilon'_b - \varepsilon'_a)`:

.. math::

   \sigma'(\varepsilon') = \sigma'_a + E'_a(\varepsilon' - \varepsilon'_a)
   \left[Q + \frac{1 - Q}{\big(1 + |E'_a(\varepsilon' - \varepsilon'_a)/(\sigma'_{ch} - \sigma'_a)|^R\big)^{1/R}}\right]

The unloading slope decreases with the largest strain :math:`\varepsilon'_{\max}` (absolute value) reached on an envelope, :math:`E'_a = E'_s\big(0.82 + 1/(5.55 + 1000\,\varepsilon'_{\max})\big)`, an effect that is also included in the model of Dodd & Restrepo-Posada (1995), and the curvature exponent is :math:`R = (f'_y/E'_s)^{R_1}\,R_2\,(1 - R_3|\varepsilon'_b - \varepsilon'_a|)`. The internal parameter :math:`a \in (0, 1)` satisfies the dimensionless, strictly monotonic equation :math:`a(1 - a^R)/(1 - a) = (E'_{\mathrm{sec}} - E'_b)/(E'_a - E'_{\mathrm{sec}})`, solved via safeguarded Newton-bisection to :math:`10^{-12}` independently of stress units. With it, :math:`Q = (E'_{\mathrm{sec}}/E'_a - a)/(1 - a)` and :math:`\sigma'_{ch} = \sigma'_a + E'_a(\varepsilon'_b - \varepsilon'_a)\,a/(1 - a^R)^{1/R}`.

With ``'-IsoHard'``, the accumulated plastic strain :math:`\varepsilon_p` shortens the yield plateau in tension and compression, :math:`\varepsilon_{sh,\mathrm{loc}} = \max(\text{limit},\, 1 - a_1 \varepsilon_p)(\varepsilon_{sh} - \varepsilon_y) + \varepsilon_y`. Here :math:`\varepsilon_p` is the plastic strain summed over all half cycles, less the largest plastic strain reached on an envelope. It also includes, in advance, an estimate of the half cycle up to the target point of the new branch, so the plateau is shorter already after the first reversal. The length is calculated at a reversal from an envelope or from a branch that leads to one. If a sub-loop returns to the branch that it left, the previous length is used again.

.. figure:: /_static/ReinforcingSteel/cyclic_comparison.svg
   :align: center
   :width: 100%
   :alt: Cyclic hysteresis comparison of ReinforcingSteel against SteelDRC and Steel02, and isotropic hardening effect

   Cyclic response and isotropic hardening: (a) cyclic hysteresis (:math:`\pm 0.5\%` to :math:`\pm 4\%`), where ``ReinforcingSteel`` (:math:`W = 173.1\ \mathrm{MJ/m^3}`) and ``SteelDRC`` (:math:`187.2\ \mathrm{MJ/m^3}`) capture nonlinear hardening and tension-compression asymmetry whereas ``Steel02`` and ``Steel4`` with bilinear hardening (:math:`132.6` and :math:`132.9\ \mathrm{MJ/m^3}`) give lower peak stresses and about 23% less dissipated energy; (b) ``'-IsoHard'`` (:math:`a_1 = 4.3`, ``limit = 0.01``) for a steel with a longer plateau (:math:`\varepsilon_{sh} = 2\%`), cycles of :math:`\pm 0.4\%` to :math:`\pm 1.2\%` and loading to 4%: hardening starts earlier.

Buckling models (``'-GABuck'`` and ``'-DMBuck'``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Both buckling models measure compressive buckling strain relative to the zero-stress unloading strain :math:`e_{\mathrm{cross}}` recorded upon reversal from the peak tensile excursion (:math:`e_{\mathrm{cross}} = 0` in monotonic compression, updated monotonically via :math:`e_{\mathrm{cross}} \leftarrow \max(e_{\mathrm{cross}},\, \varepsilon'_a - \sigma'_a/E'_s)` whenever reversing from tension :math:`\sigma'_a > 0`).

* **Dhakal & Maekawa (2002)** (``'-DMBuck'``): With the unit-independent buckling parameter :math:`\lambda_p = \sqrt{2000\,\varepsilon'_y}\,(L/D)` (matching :math:`\sqrt{f_y/100}\,(L/D)` in MPa when :math:`E_s = 200\ \mathrm{GPa}`), intermediate strain :math:`\varepsilon^* = -\max(7,\, 55 - 2.3\lambda_p)\,\varepsilon'_y`, unbuckled backbone stress :math:`f^*_L = \sigma'_{\mathrm{env}}(\varepsilon^*)`, and intermediate stress :math:`f^* = \min\big(-0.2 f'_y,\; f^*_L \min(1,\, \alpha(1.1 - 0.016\lambda_p))\big)`, the buckled stress for :math:`\sigma' < 0` and :math:`e = \varepsilon' - e_{\mathrm{cross}} < -\varepsilon'_y` is :math:`\sigma'_b = \phi_{DM}(e)\,\sigma'`, where:

  .. math::

     \phi_{DM}(e) =
     \begin{cases}
     1 - \left(1 - \dfrac{f^*}{f^*_L}\right)\dfrac{e + \varepsilon'_y}{\varepsilon^* + \varepsilon'_y}, & \varepsilon^* \le e < -\varepsilon'_y \\[10pt]
     \min\!\left(1,\; \dfrac{\min\!\big(-0.2 f'_y,\; f^* - 0.02 E'_s(e - \varepsilon^*)\big)}{\sigma'_{\mathrm{env}}(e)}\right), & e < \varepsilon^*
     \end{cases}

  On the monotonic compression backbone (:math:`\sigma' = \sigma'_{\mathrm{env}}(e)`), this reproduces Dhakal & Maekawa (2002) Eqs. (2)–(3) and the :math:`-0.2 f'_y` residual plateau. For the steel in the figures, a bar with :math:`L/D \le 4` loses almost no strength up to a strain of 2.5%, and from :math:`L/D = 10` on the compressive strength is about equal to the yield stress. The stress is continuous at reversals and where it changes sign, and the tangent is its derivative, :math:`d\sigma'_b/d\varepsilon' = \phi_{DM} E'_t + \sigma' d\phi_{DM}/de`.

* **Gomes & Appleton (1997)** (``'-GABuck'``): For :math:`\varepsilon' < e_{\mathrm{cross}}`, the buckling ratio is :math:`f_{sb} = \beta\sqrt{32/(e_{\mathrm{cross}} - \varepsilon')}/(3\pi\,L/D)` with corner smoothing :math:`s = 1 - 0.1\max(0,\, 0.25 - |f_{sb} - 1|)/0.25`, interpolated reduction factor :math:`\eta = \min(f_{sb}, 1)\,s\,(1 - r) + r`, and reference stress :math:`f_{\mathrm{ref}} = \gamma f'_{su}`:

  .. math::

     \sigma'_b = f_{\mathrm{ref}} - \frac{\eta + \gamma}{1 + \gamma}\,(f_{\mathrm{ref}} - \sigma')

  The reduction starts at :math:`f_{sb} = 1.25`, which is :math:`\varepsilon' - e_{\mathrm{cross}} \approx -0.23\,(\beta D/L)^2`, for example -0.23% for :math:`L/D = 10` and :math:`\beta = 1`. Setting ``r = 0.0`` applies full Gomes-Appleton buckling; ``r = 1.0`` yields :math:`\eta = 1` and recovers the unbuckled curve identically.

.. figure:: /_static/ReinforcingSteel/buckling_models.svg
   :align: center
   :width: 100%
   :alt: Dhakal-Maekawa monotonic compression buckling compared with the equations of the paper, and effect of beta and r in the Gomes-Appleton model

   Buckling models: (a) ``'-DMBuck'`` monotonic compression for :math:`L/D \in \{5, 8, 12, 15\}` compared with Eqs. (2)–(3) of Dhakal & Maekawa (2002), including the residual stress :math:`-0.2 f'_y` (markers, calculated separately; largest difference :math:`2 \times 10^{-13}\ \mathrm{MPa}`), and with the original version for :math:`L/D = 12` (dashed); (b) ``'-GABuck'`` (:math:`L/D = 10, \gamma = 0.5`) after tension to 3%: effect of ``beta``, which the original version ignores, and of ``r``.

Low-cycle fatigue and cyclic degradation (``'-CMFatigue'``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The plastic strains :math:`\varepsilon_{p,i}` of the half cycles accumulate Miner's damage :math:`D = \sum (\varepsilon_{p,i}/C_f)^{1/\alpha}` (Brown & Kunnath, 2004). :math:`\varepsilon_{p,i}` is the whole range from one reversal to the next, not half of it, and :math:`C_f` and :math:`C_d` must be given for this range. The half cycle of an envelope continues when a sub-loop returns to it, and envelope-reversal origins ``Te_env[2]`` are tracked independently of the historical extremes ``TeAbsMax``/``TeAbsMin`` with monotonic damage irreversibility (:math:`dD \ge 0`), so both sub-loop returns and variable-amplitude reversals from an envelope are continuous without stress jumps. With :math:`d_1 = (C_f/C_d)^{1/\alpha}` (or ``0`` when ``Cd = 0``), the stress reduction factor uses a :math:`C^1`-smooth cubic Hermite transition across the fracture window :math:`D \in [1.0, 1.04]`:

.. math::

   s_f(D) =
   \begin{cases}
   \max(0,\; 1 - d_1 D), & D \le 1.0 \\[4pt]
   \max(0,\; 1 - d_1 D)\,\big(1 - 3t^2 + 2t^3\big), & 1.0 < D < 1.04,\quad t = \dfrac{D - 1.0}{0.04} \\[6pt]
   0, & D \ge 1.04
   \end{cases}

* ``Cd > 0`` applies progressive cyclic strength degradation prior to fracture (:math:`D \le 1.0`), followed by :math:`C^1`-smooth softening to zero over :math:`D \in (1.0, 1.04)`. For :math:`D \le 1.0` the formula is identical to the classical linear law, while eliminating the :math:`56.5\times` slope kink at :math:`D = 1.0` that previously trapped pure Newton in limit cycles during simultaneous bar fracture.
* ``Cd = 0`` disables pre-fracture strength degradation while retaining Coffin-Manson fracture over :math:`D \in (1.0, 1.04)`.
* Fatigue fracture is evaluated in the trial state and only becomes permanent upon ``commitState()``; a rejected Newton iteration with a large trial strain never permanently kills the bar.

With :math:`C_f = 0.26`, :math:`\alpha = 0.506` and :math:`C_d = 0`, the steel in the figures breaks in half cycle 58 for strains of ±2%, 25 for ±3% and 14 for ±4%.

The typical values :math:`C_f = 0.26`, :math:`\alpha = 0.506` and :math:`C_d = 0.389` are starting values from tests on bars with a slenderness ratio of 6 (Brown & Kunnath, 2000). The data are limited, and the parameters should be calibrated for bars embedded in concrete. Values from other sources can refer to the strain amplitude, which is half of the range used here, or to full cycles, and must be converted.

.. figure:: /_static/ReinforcingSteel/fatigue_and_fixes.svg
   :align: center
   :width: 100%
   :alt: Coffin-Manson low-cycle fatigue at 3 percent strain, and the jump of the original version with -DMBuck

   Fatigue, and a jump of the original version: (a) ``'-CMFatigue'`` (:math:`C_f = 0.26, \alpha = 0.506`) under :math:`\pm 3\%` cycling comparing ``Cd = 0.389`` (cyclic degradation + fracture) and ``Cd = 0`` (fracture only); (b) ``'-DMBuck'`` (:math:`L/D = 10`): the original version has a jump of 703 MPa at the start of unloading from tension after compression, the updated version has none.

Comparison with other OpenSees steel materials
----------------------------------------------

For the reference ductile steel (:math:`f_y = 420\ \mathrm{MPa}`, :math:`f_u = 630\ \mathrm{MPa}`, :math:`E_s = 200\ \mathrm{GPa}`, :math:`E_{sh} = 8\ \mathrm{GPa}`, :math:`\varepsilon_{sh} = 1\%`, :math:`\varepsilon_u = 10\%`, equivalent bilinear ratio :math:`b = 0.01072`):

.. list-table:: Monotonic and cyclic comparison (:math:`\pm 0.5\%` to :math:`\pm 4\%`)
   :header-rows: 1
   :widths: 26 15 15 15 14 15

   * - Material
     - :math:`\sigma(4\%)` [MPa]
     - :math:`\sigma(\varepsilon_u)` [MPa]
     - Compression/tension ratio at :math:`\pm 4\%`
     - Cyclic :math:`\sigma_{\max}` [MPa]
     - Dissipated energy [MJ/m³]
   * - ``ReinforcingSteel`` (updated)
     - 576.68
     - 630.00
     - 1.0941
     - 635.4
     - 173.05
   * - ``SteelDRC`` (:math:`P_{sh} = 3.21`)
     - 576.61
     - 630.00
     - 1.0941
     - 623.4
     - 187.23
   * - ``Dodd_Restrepo``
     - 575.00
     - 630.00
     - 1.0942
     - 639.3
     - 194.96
   * - ``Steel4`` (``-kin`` + ``-ult``)
     - 501.30
     - 622.69
     - 1.0000
     - 491.8
     - 132.86
   * - ``Steel02`` (:math:`b = 0.0107`)
     - 501.30
     - 630.00
     - 1.0000
     - 491.8
     - 132.57

The input of the materials was:

.. code-block:: python

   ops.uniaxialMaterial('ReinforcingSteel', 1, 420.0, 630.0, 200000.0, 8000.0, 0.01, 0.10)
   ops.uniaxialMaterial('SteelDRC', 2, 200000.0, 420.0, 0.10, 630.0, 0.01, '-Psh', 3.21)
   ops.uniaxialMaterial('Dodd_Restrepo', 3, 420.0, 630.0, 0.01, 0.10, 200000.0, 0.04, 575.0)
   ops.uniaxialMaterial('Steel4', 4, 420.0, 200000.0, '-kin', 0.010725, 18.0, 0.925, 0.15, '-ult', 630.0, 20.0)
   ops.uniaxialMaterial('Steel02', 5, 420.0, 200000.0, 0.010725, 18.0, 0.925, 0.15)

.. list-table:: ``-DMBuck`` monotonic compression compared with Eqs. (2)–(3) of Dhakal & Maekawa (2002) (:math:`\alpha = 1.0`)
   :header-rows: 1
   :widths: 12 22 22 22 22

   * - :math:`L/D`
     - :math:`\varepsilon = -4\%` model [MPa]
     - :math:`\varepsilon = -4\%` equations [MPa]
     - :math:`\varepsilon = -8\%` model [MPa]
     - :math:`\varepsilon = -8\%` equations [MPa]
   * - 5.0
     - -606.49
     - -606.49
     - -601.59
     - -601.59
   * - 8.0
     - -494.45
     - -494.45
     - -330.33
     - -330.33
   * - 12.0
     - -231.30
     - -231.30
     - -91.50
     - -91.50
   * - 15.0
     - -183.93
     - -183.93
     - -91.50
     - -91.50

Convergence behavior and nonlinear stability
--------------------------------------------

The tangent is the derivative of the stress for all options, including both buckling models and fatigue. With it, Newton-Raphson iterations on a 2D RC fiber section (500×500 mm column, ``Concrete01``, :math:`N = -800\ \mathrm{kN}`, cyclic curvature up to :math:`\pm 1.6 \times 10^{-4}\ \mathrm{mm}^{-1}`) need fewer iterations and fail in fewer steps. In each step the axial strain was found for a given curvature. The calculation was made with the material code in a separate program, not with an OpenSees analysis, and a step that did not converge is counted as 25 iterations:

.. list-table:: 2D RC fiber-section cyclic benchmark (pure Newton-Raphson, max 25 iterations/step)
   :header-rows: 1
   :widths: 36 22 22 20

   * - Configuration
     - Original: iterations (failed steps)
     - Updated: iterations (failed steps)
     - Reduction
   * - Base (no buckling)
     - 2819 (0)
     - 2819 (0)
     - Identical baseline
   * - ``-GABuck`` (:math:`L/D=10, \beta=1.0, r=0.2, \gamma=0.5`)
     - 6147 (25)
     - 3094 (9)
     - iters **-50%**, fails **-64%**
   * - ``-DMBuck`` (:math:`L/D=10, \alpha=1.0`)
     - 9054 (267)
     - 3512 (29)
     - iters **-61%**, fails **-89%**
   * - ``-CMFatigue`` (:math:`C_f=0.35, \alpha=0.506, C_d=0.45`) + ``-GABuck`` (:math:`L/D=10, \beta=1.0, r=0.3, \gamma=0.5`)
     - 5097 (12)
     - 3131 (8)
     - iters **-39%**, fails **-33%**

In a second, simpler section model the number of iterations also fell with all options, but the number of steps that did not converge fell only with ``-DMBuck`` (from 134 to 10); with ``-GABuck`` it stayed the same (6), and with ``-GABuck`` and ``-CMFatigue`` it rose from 5 to 8.

With ``-GABuck``, some steps at a large curvature can need a smaller step where the original version does not, for example when the concrete crushes while the bar buckles. The tangent is still the derivative of the stress there, but the stiffness of the section changes suddenly. Dividing a step that does not converge into halves was enough in the tests.

Four-level OpenSees structural verification and experimental validation
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

In addition to section-level tests, a controlled identical-codebase A/B verification matrix was executed across four structural levels (211 paired ``ReinforcingSteel`` analyses + 45 reference-material controls using ``Steel02``, ``Steel4``, and ``SteelDRC``, which matched to 0.0 %; 685 total HPC runs) under strict ``Newton`` (``NormDispIncr`` :math:`10^{-8}`, max 30 iterations, max 4 halvings, zero algorithm switching):

.. list-table:: Controlled four-level OpenSees structural benchmark matrix (Original vs. Updated, strict pure Newton)
   :header-rows: 1
   :widths: 34 8 20 14 14 10

   * - Benchmark Level (``ReinforcingSteel``)
     - Runs
     - Completed
     - Elem Failures
     - Mat Failures
     - Paired Time
   * - L1: Fiber sections (``zeroLengthSection``)
     - 38
     - 23 → 31
     - 0 → 0
     - 158 → 72
     - -24.1 %
   * - L2: Cyclic RC cantilevers (disc./step/units)
     - 78
     - 32 → 70
     - 362 → 80
     - 464 → 492
     - -31.4 %
   * - L3: Cyclic multistory RC frames (2S & 4S)
     - 28
     - 5 → 14
     - 1330 → 51
     - 7610 → 229
     - -57.2 %
   * - L4: Dynamic NRHA (11 suites, 2S & 4S)
     - 67
     - **44 → 67 (100 %)**
     - **149 → 2**
     - **645 → 12**
     - -34.5 %
   * - **All 4 levels combined**
     - **211**
     - **104 → 182 (86.3 %)**
     - **1841 → 133 (-92.8 %)**
     - **8877 → 805 (-90.9 %)**
     - **-38.9 %**

Key structural and experimental verification highlights:

* **Combined buckling + fatigue + isotropic hardening:** On the benchmark cyclic RC cantilever (500×500 mm, :math:`H = 3.5\ \mathrm{m}`, two ``forceBeamColumn`` elements, P-Delta, 19 targets to :math:`\pm 4\%` drift), all 12 buckling and combined configurations—including ``-GABuck`` and ``-DMBuck`` with ``-CMFatigue`` and ``-IsoHard``—reached **19/19** under strict ``Newton`` (with smooth sequential fracture of all 8 extreme bars, 0 element compatibility failures for the ``-GABuck`` triple combination, and a 63× runtime speedup on ``-DMBuck`` + ``-CMFatigue``). On the 2-story cyclic RC frame, ``-GABuck`` + ``-CMFatigue`` + ``-IsoHard`` reduced global iterations by 33.5 %, runtime by 75.9 %, and element compatibility failures from 114 to 0.
* **``SetMP()`` conditioning and unit invariance:** Across 4,737,056 internal ``SetMP()`` calls in 167 structural analyses, safeguarded Newton solved 85.31 % (mean 5.40 iterations, max dimensionless residual :math:`4.79 \times 10^{-8}`), with exact linear fallbacks strictly on collinear/zero-span chords. Structural cantilever analyses in ``N-mm``, ``kN-m``, and ``kip-in`` agreed to :math:`< 5.5 \times 10^{-7}\%` on peak base shear.
* **Experimental and literature validation:** Validated against Monti & Nuti (1992) / Dhakal & Maekawa (2002) (monotonic error :math:`89.74\ \mathrm{MPa} \to 5.7 \times 10^{-14}\ \mathrm{MPa}`, cyclic jump :math:`656.9 \to 1.06\ \mathrm{MPa}`), Bae et al. (2005) (:math:`L/D = 4\text{--}10`, max error :math:`< 4.6 \times 10^{-13}\ \mathrm{MPa}`), Dodd & Restrepo-Posada (1995) (0.00000 MPa closure across 16 nested cycles), Brown & Kunnath (2004) (exact :math:`2N_f` life; variable-amplitude reversal jump reduced 909× from 2.55 MPa to 0.0028 MPa), Kashani et al. (2013) (B500B coupled buckling + fatigue), and PEER Lehman & Moehle (2000) Circular RC Bridge Column 415 (21/21 drift targets to :math:`\pm 5\%` across ``-DMBuck``, ``-GABuck``, and combined buckling + fatigue + isotropic hardening).

.. tip::

   When modeling severe bar buckling or fatigue fracture in nonlinear frame elements, ``Newton`` converges well along smooth branches, while two structural regimes benefit from specific solver/element choices:

   * **Global P-Delta softening peaks (:math:`dV/du = 0`):** Interior partially yielded integration points flipping between plastic loading and elastic unloading can stall undamped ``Newton`` regardless of steel model (observed identically with ``Steel02``). Use ``NewtonLineSearch`` or ``SecantNewton`` (or adaptive fallback via ``openseespy.solvers``).
   * **Fine force-based meshes:** In ``forceBeamColumn`` elements where the base integration weight is much smaller than the section depth (e.g., 7 Gauss-Lobatto IPs on short elements), softening localization (Coleman & Spacone, 2001) can concentrate curvature; regularized plastic-hinge integration (``HingeRadau``) or ``dispBeamColumn`` avoids localization and achieved 19/19 completion across all material combinations.

White-noise and nonlinear energy verification
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Following the `OpenSees Digital uniaxial white-noise protocol <https://openseesdigital.com/white-noise/uniaxial/>`_, the updated material was verified under increasing-amplitude cycles, 5000-step white-noise histories (200 random pulses, ``seed = 298650``), prescribed cyclic amplitudes spanning :math:`0.5\varepsilon_y` to :math:`1.2\varepsilon_u` (five repeated cycles at each amplitude), and more than 28 nested sub-loops, which is the limit of the memory. Across all configurations, total work since the virgin state remains non-negative, stabilized closed loops never generate energy, and ``getEnergy()`` matches numerical trapezoidal integration :math:`\int \sigma\,d\varepsilon` to :math:`< 10^{-7}`.

.. figure:: /_static/ReinforcingSteel/white_noise.svg
   :align: center
   :width: 100%
   :alt: Increasing-amplitude and 5000-step white-noise strain histories and ReinforcingSteel responses with -DMBuck and -GABuck + -IsoHard

   Verification under increasing-amplitude cycles (left) and a 5000-step white-noise strain history (right, 200 pulses, ``seed = 298650``): (a, b) strain histories; (c, d) without options and with ``-DMBuck`` (:math:`L/D = 10, \alpha = 0.9`); (e, f) without options and with ``-GABuck`` (:math:`L/D = 10, \beta = 1.0, r = 0.3, \gamma = 0.5`) with ``-IsoHard`` (:math:`a_1 = 4.3, \text{limit} = 0.05`).

Changes, limits and known limitations
-------------------------------------

Changes from the original version
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The updated ``ReinforcingSteel`` contains **31 corrections** of the 2003–2006 implementation and of the update itself:

1. **Parameter** ``beta`` **of** ``'-GABuck'``: it was ignored, because a local variable with the same name was always 1.0.
2. **Start of buckling:** the strain at which the stress is zero after unloading from tension is now recorded at each reversal from tension. The original version mixed two measures of strain, which gave a jump of 703 MPa during unloading from tension after compression, and delayed buckling in monotonic compression.
3. ``'-DMBuck'``: follows Eqs. (2)–(3) of Dhakal and Maekawa. Jumps at reversals, tensile stress from the buckling reduction, a higher strength than without buckling for small :math:`L/D`, and a division by zero are removed.
4. **Tangent:** the derivative of the stress for all options. In the original version it was wrong with buckling and fatigue, by up to 1887 MPa.
5. **Menegotto-Pinto curves:** the equation of the curve is solved in dimensionless form with proper conditioning for :math:`R_{\min} \ge 10^6` and stress-scaled tolerances, so the result is identical across Pa, MPa, GPa, kPa, and ksi.
6. **Backbone:** stress and tangent are continuous for any length of the yield plateau. Short plateaus (``eps_sh`` up to about ``2 fy/Es``) had a stress jump of 28 MPa for ``fy = 420`` MPa. Steel without a plateau, with a low ``Esh``, and with ``fu = fy`` and ``Esh = 0`` can be used.
7. ``'-IsoHard'``: the plateau is shortened only when an envelope is left, equally in tension and compression. Sub-loops changed it before, with jumps of up to 8 MPa, and up to 14 MPa with buckling. The buckling reduction now refers to the backbone with the full plateau.
8. ``'-CMFatigue'``: fracture is decided on the trial state and becomes permanent at ``commitState()``, so an abandoned iteration cannot break the bar. Damage is continuous on sub-loop return to an envelope and on variable-amplitude envelope reversals (via dedicated ``Te_env[2]`` reversal-origin tracking, eliminating the former jump of up to 9 MPa), and the fracture transition over :math:`D \in [1.0, 1.04]` uses a :math:`C^1`-smooth cubic Hermite ramp.
9. **Sub-loops:** repeated sub-loops return to the branch that they left, and 28 nested reversals are remembered instead of 8. In the original version the stress was wrong in deeper loops, which are common when the amplitude decreases slowly.
10. **State and databases:** complete in ``revertToLastCommit()``, ``revertToStart()``, ``getCopy()``, and versioned ``sendSelf()``/``recvSelf()`` (458 doubles, ``formatVersion = 1``) with backward-compatible ``FileDatastore`` restoration of legacy 207-entry databases. ``getEnergy()`` includes buckling and fatigue.
11. **Large steps:** a reversal just after yielding is also recorded if the first step back goes below the yield strain. In the original version the bar returned along the envelope.
12. **Input:** ``alpha`` of ``'-DMBuck'`` and the values of ``'-IsoHard'`` can be omitted, and invalid values are rejected.

Limits, compatibility and tests
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

* **Input validation:** all mandatory and optional parameters must be finite (``NaN`` and ``±Inf`` are rejected); mandatory bounds require ``fy > 0``, ``fu >= fy``, ``Es > 0``, ``0 <= Esh < Es``, ``eps_ult > eps_sh``; optional bounds require ``lsr >= 0``, ``beta > 0``, ``0 <= r <= 1``, ``gamma >= 0`` (``-GABuck``), ``0.75 <= alpha <= 1.0`` (``-DMBuck``), ``Cf >= 0``, ``Cd >= 0``, ``alpha > 0`` when ``Cf > 0`` (``-CMFatigue``), ``a1 >= 0``, ``0 < limit <= 1`` (``-IsoHard``), and ``R1 >= 0, R2 > 0, R3 >= 0`` (``-MPCurveParams``). If ``eps_sh < fy/Es``, a warning is given and ``eps_sh = fy/Es`` (no yield plateau) is used. Trial strains ``< -0.95`` or non-finite return an error.
* **Effect on existing unbuckled models:** without buckling, fatigue and ``-IsoHard``, and with a clear yield plateau, the stress agrees with released versions if there are no more than 8 nested reversals and the steps are small: the largest difference was ``0.1 MPa`` in 399 of 400 random histories with sub-loops. The remaining one had deeper loops. There are three exceptions:

  * With deeper loops, the difference was above 10 MPa in about 10% of the steps and at most 149 MPa in 200 random histories of 120 half cycles, with amplitudes that first increase and then decrease. The dissipated energy differed by less than 1%.
  * With large steps, the difference after a reversal just beyond the yield strain can be large, 183 MPa in one case with steps of 0.0013.
  * With a short plateau (``eps_sh`` below about ``2 fy/Es``), released versions have a stress jump at the start of hardening.

* **Saved models** (``save``/``restore``): ``sendSelf()``/``recvSelf()`` serialize a versioned ``86 + 12*(LastRule_RS/2 + 1) = 458``-double state vector (``formatVersion = 1``). Non-datastore channels (e.g., MPI) strictly enforce matching sizes and versions. For ``FileDatastore`` databases, ``recvSelf()`` also supports backward-compatible restoration of legacy 207-entry (``LastRule_RS = 20``) databases saved by earlier OpenSees versions, reconstructing ``fy``, ``fu``, ``Es``, and ``esu`` to machine precision from stored natural coordinates and emitting a once-per-process diagnostic for fields omitted in the legacy format (``Energy``, ``TeCross``, and ``Te_env``).
* **Nested memory depth:** 28 nested reversals are remembered (``LastRule_RS = 60``). In deeper sub-loops the two innermost loops are dropped, and the stress is different until the loops are closed. Such deep loops did not occur in the 200 histories described above, or in 200 white-noise histories of 200 pulses. ``LastRule_RS`` in ``ReinforcingSteel.h`` must be divisible by 4, and OpenSees must be compiled again after a change. The larger memory needs 3.8 kB instead of 1.9 kB for each bar and does not make the calculation noticeably slower.
* **Yield plateau with** ``-IsoHard``: the plateau is shortened when an envelope is left. Sub-loops within an unloading or reloading branch do not change it. The buckling reduction always refers to the backbone with the full plateau.
* **Variable-amplitude** ``-CMFatigue`` **continuity:** envelope reversal origins are stored in ``Te_env[2]``/``Ce_env[2]`` separately from ``TeAbsMax``/``TeAbsMin``, and damage accumulation is strictly non-decreasing, removing the former stress jump (up to 9 MPa) when reversing from an envelope below the historical peak strain.
* **Recorders:** the stress and strain of a bar in a fiber section can be recorded with the response ``stressStrain``, and the work done on the material per unit volume with ``energy``, for example ``ops.recorder('Element', '-file', 'energy.out', '-ele', 1, 'section', 'fiber', y, z, matTag, 'energy')``. The damage cannot be recorded.
* **Fracture message:** when a bar fractures, a warning with the material tag is printed once, at the committed step.
* **Validation scope:** 12,547 C++ checks (``tests/test_reinforcing_steel.cpp``) and 127 ``pytest`` tests (``tests/test_reinforcing_steel.py``) pass, covering uniaxial rules, consistent tangents, variable-amplitude ``-CMFatigue``, :math:`C^1` fracture smoothing, real 207-entry legacy ``FileDatastore`` restore, cyclic RC cantilevers, a 2-story RC frame, and NRHA, alongside 685 controlled HPC structural simulations and 6 experimental/literature validation benchmarks.

Meaning of the parameters
-------------------------

.. figure:: /_static/ReinforcingSteel/ReinfSteel2430.png
   :align: center
   :width: 60%

   Material constants

.. figure:: /_static/ReinforcingSteel/ReinfSteel2431.png
   :align: center
   :width: 60%

   Definition of the slenderness ratio

.. figure:: /_static/ReinforcingSteel/ReinfSteel2432.png
   :align: center
   :width: 60%

   Buckling parameters

.. figure:: /_static/ReinforcingSteel/ReinfSteel2438.png
   :align: center
   :width: 60%

   Strain and stress of a half cycle

.. figure:: /_static/ReinforcingSteel/ReinfSteel2439.png
   :align: center
   :width: 60%

   Coffin-Manson constants

.. figure:: /_static/ReinforcingSteel/ReinfSteel2442.png
   :align: center
   :width: 60%

   Strength reduction

References
----------

* Chang, G. A., and Mander, J. B. (1994). *Seismic Energy Based Fatigue Damage Analysis of Bridge Columns: Part I — Evaluation of Seismic Capacity*. Technical Report NCEER-94-0006, State University of New York at Buffalo.
* Dodd, L. L., and Restrepo-Posada, J. I. (1995). Model for predicting cyclic behavior of reinforcing steel. *Journal of Structural Engineering*, ASCE, 121(3), 433-445.
* Gomes, A., and Appleton, J. (1997). Nonlinear cyclic stress-strain relationship of reinforcing bars including buckling. *Engineering Structures*, 19(10), 822-826.
* Dhakal, R. P., and Maekawa, K. (2002). Modeling for postyield buckling of reinforcement. *Journal of Structural Engineering*, ASCE, 128(9), 1139-1147.
* Brown, J., and Kunnath, S. K. (2000). *Low-Cycle Fatigue Behavior of Longitudinal Reinforcement in Reinforced Concrete Bridge Columns*. Technical Report MCEER-00-0007.
* Brown, J., and Kunnath, S. K. (2004). Low-cycle fatigue failure of reinforcing steel bars. *ACI Materials Journal*, 101(6), 457-466.
* Monti, G., and Nuti, C. (1992). Nonlinear cyclic behavior of reinforcing bars including buckling. *Journal of Structural Engineering*, ASCE, 118(12), 3268-3284.
* Bae, S., Mieses, A. M., and Bayrak, O. (2005). Inelastic buckling of reinforcing bars. *Journal of Structural Engineering*, ASCE, 131(2), 314-321.
* Kashani, M. M., Crewe, A. J., and Alexander, N. A. (2013). Nonlinear stress-strain behaviour of corrosion-damaged reinforcing bars including inelastic buckling. *Engineering Structures*, 48, 417-429.
* Lehman, D. E., and Moehle, J. P. (2000). *Seismic Performance of Well-Confined Concrete Bridge Columns*. PEER Report 1998/01, University of California, Berkeley.
* Coleman, J., and Spacone, E. (2001). Localization issues in force-based frame elements. *Journal of Structural Engineering*, ASCE, 127(11), 1257-1265.
* Mohle, J., and Kunnath, S. (2006). `Uniaxial Material Model for Reinforcing Steel Incorporating Buckling and Low-Cycle Fatigue <https://opensees.berkeley.edu/workshop/OpenSeesDays2006_presentations/C4_UniaxialMaterialModelforReinforcingSteelIncorporatingBucklingandLowCycleFatigue_2006_Mohle.pdf>`__. Presentation, OpenSees Days 2006.
* Kunnath, S. K., Heo, Y., and Mohle, J. F. (2009). Nonlinear uniaxial material model for reinforcing steel bars. *Journal of Structural Engineering*, ASCE, 135(4), 335-343.

.. seealso::

   `Original OpenSees Wiki Notes <http://opensees.berkeley.edu/wiki/index.php/Reinforcing_Steel_Material>`_

Code Developed by: **Jon Mohle** and **Sashi Kunnath** (University of California, Davis).

Updated by: **Marin Grubišić** (University of Osijek, GRIT Engineering, Osijek, Croatia; marin.grubisic@gfos.hr), January 2027.
