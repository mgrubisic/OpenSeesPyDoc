.. include:: sub.txt

==================
 Concrete04
==================

.. function:: uniaxialMaterial('Concrete04', matTag, fc, epsc, epscu, Ec, <fct, et, <beta>>, <'-cyclic', rule>)
   :noindex:

   This command is used to construct a uniaxial Popovics concrete material object with degraded linear unloading/reloading stiffness according to the work of Karsan-Jirsa and tensile strength with exponential decay. The cyclic unloading and reloading rules of Martinez-Rueda and Elnashai are available as an option via ``'-cyclic', 'MartinezRueda'``.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``fc`` |float|                        floating point value defining concrete compressive strength at 28 days
                                         (compression is negative)
   ``epsc`` |float|                      floating point value defining concrete strain at maximum strength
   ``epscu`` |float|                     floating point value defining concrete strain at crushing strength
   ``Ec`` |float|                        floating point value defining initial stiffness
   ``fct`` |float|                       floating point value defining maximum tensile strength of concrete
                                         (optional; requires ``et``)
   ``et`` |float|                        floating point value defining ultimate tensile strain of concrete
                                         (optional; required if ``fct`` is given)
   ``beta`` |float|                      floating point value defining the exponential curve parameter for residual
                                         tensile stress (as a factor of ``fct``) at ``et`` (optional; default ``0.1``)
   ``rule`` |str|                        cyclic unloading and reloading rules (optional): ``'KarsanJirsa'`` (default)
                                         or ``'MartinezRueda'`` (alias ``'MartinezRuedaElnashai'``), see below
   ===================================   ===========================================================================

.. note::

   #. Compressive concrete parameters should be input as negative values (if input as positive, they will be converted to negative internally).
   #. The envelope of the compressive stress-strain response is defined using the model proposed by Popovics (1973). If the user defines :math:`E_c = 57000\sqrt{|f'_{cc}|}` (in psi units), then the envelope curve is identical to that proposed by Mander et al. (1988).
   #. Model Characteristic (default ``'KarsanJirsa'`` rules): For loading in compression, the envelope to the stress-strain curve follows the model proposed by Popovics (1973) until the concrete crushing strain ``epscu`` is reached, beyond which the compressive stress is zero. For unloading and reloading in compression, the Karsan-Jirsa model (1969) is used to determine the linear slope of the curve; unloading and reloading follow the same straight line. For tensile loading, an exponential curve is used to define the envelope, and secant stiffness is used for tensile unloading and reloading.

   .. figure:: /_static/Concrete04/Concrete04A.png
     :align: center
     :figclass: align-center

   .. figure:: /_static/Concrete04/Concrete04B.png
     :align: center
     :figclass: align-center


Cyclic rules of Martinez-Rueda and Elnashai
-------------------------------------------

.. note::

   The option ``'-cyclic'`` is under development. It is not in the released wheels. The source code is proposed for the official OpenSees in `pull request 1933 <https://github.com/OpenSees/OpenSees/pull/1933>`_.

With the default ``'KarsanJirsa'`` rules, ``Concrete04`` unloads and reloads in compression along the same degraded straight line, so repeated compressive cycles dissipate no hysteretic energy. With ``'-cyclic', 'MartinezRueda'`` the material retains the identical Popovics monotonic compressive envelope while following the unloading, reloading, inelastic-strain, and tensile degradation rules of Martinez-Rueda and Elnashai (1997). The material ``con_ma`` of SeismoStruct is based on the same rules, with three differences (see the comparison below). Without the option, the response of the material does not change.

.. code-block:: python

   # Confined concrete (MPa), gradual tension softening (recommended with tension)
   ops.uniaxialMaterial('Concrete04', 1, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.001, 0.1, '-cyclic', 'MartinezRueda')

   # Confined concrete (MPa), sudden drop at cracking as in the paper (et = 0)
   ops.uniaxialMaterial('Concrete04', 2, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.0, 0.1, '-cyclic', 'MartinezRueda')

   # Unconfined concrete (MPa), compression only ('-cyclic' directly after Ec)
   ops.uniaxialMaterial('Concrete04', 3, -30.0, -0.002, -0.01, 27386.0, '-cyclic', 'MartinezRueda')

.. figure:: /_static/Concrete04/cyclic_response.svg
   :align: center
   :width: 100%
   :alt: Stress and strain of unconfined and confined concrete with the default and the new cyclic rules

   Default rules (``KarsanJirsa``) and the rules of Martinez-Rueda and Elnashai for the same strain history, without tension: (a) unconfined concrete (:math:`E_c = 27.39\ \mathrm{GPa}`); (b) confined concrete (:math:`E_c = 27.39\ \mathrm{GPa}`). Shaded loops illustrate the hysteretic energy dissipated by ``MartinezRueda`` versus zero loop area for ``KarsanJirsa``.

Constitutive formulation
^^^^^^^^^^^^^^^^^^^^^^^^

In the equations below, compressive stresses and strains are written as positive magnitudes (:math:`f'_c = |f_c|`, :math:`\varepsilon_c = |\varepsilon_{c0}|`, :math:`\varepsilon_{cu} = |\varepsilon_{cu}|`), matching Martinez-Rueda and Elnashai (1997); OpenSeesPy input and output follow the standard sign convention (compression negative, tension positive).

* **Envelope and crushing:** the same Popovics (1973) curve up to ``epscu``:

  .. math::

     f_{\mathrm{env}}(\varepsilon) = f'_c \frac{x\,r}{r - 1 + x^r}, \qquad x = \frac{\varepsilon}{\varepsilon_c}, \qquad r = \frac{E_c}{E_c - f'_c/\varepsilon_c}

  Once :math:`\varepsilon > \varepsilon_{cu}`, crushing is permanent (:math:`f_c = 0`, :math:`E_t = 0`). Use a large ``epscu`` if the concrete must not crush.

* **Inelastic strain in three ranges:** :math:`\varepsilon_{pl}` is updated whenever a new maximum compressive strain :math:`\varepsilon_{un}` is reached (on the envelope or returning branch), always from the envelope stress :math:`f_{un} = f_{\mathrm{env}}(\varepsilon_{un})`:

  .. math::

     \varepsilon_{pl} =
     \begin{cases}
     \varepsilon_{un} - \dfrac{f_{un}}{E_c}, & 0 \le \varepsilon_{un} \le \varepsilon_{35} \\[8pt]
     \max\!\left(\varepsilon_{pl,35},\; \varepsilon_{un} - \dfrac{(\varepsilon_{un} + \varepsilon_a)\,f_{un}}{f_{un} + E_c\,\varepsilon_a}\right), & \varepsilon_{35} < \varepsilon_{un} \le 2.5\,\varepsilon_c \\[10pt]
     \dfrac{|f_f|\,\varepsilon_{un} - |\varepsilon_f|\,f_{un}}{|f_f| + f_{un}}, & \varepsilon_{un} > 2.5\,\varepsilon_c
     \end{cases}

  where :math:`\varepsilon_{35}` corresponds to :math:`0.35\,f'_c` on the ascending branch, :math:`\varepsilon_a = a\sqrt{\varepsilon_{un}\varepsilon_c}` with :math:`a = \max\!\big(\varepsilon_c/(\varepsilon_c+\varepsilon_{un}),\; 0.09\,\varepsilon_{un}/\varepsilon_c\big)`, and the focal point :math:`(\varepsilon_f, f_f)` anchored at :math:`\varepsilon_{cr} = 2.5\,\varepsilon_c` is :math:`|\varepsilon_f| = \varepsilon_{pl,cr}(f_{cr} + E_c\varepsilon_{a,cr})/(E_c\varepsilon_{cr} - f_{cr})`, :math:`|f_f| = E_c|\varepsilon_f|`.

* **Unloading:** a second-degree parabola from the reversal point :math:`(\varepsilon_0, f_0)` to :math:`(\varepsilon_{pl}, 0)` with zero tangent at :math:`\varepsilon_{pl}`:

  .. math::

     f_c(\varepsilon) = f_0 \left(\frac{\varepsilon - \varepsilon_{pl}}{\varepsilon_0 - \varepsilon_{pl}}\right)^2, \qquad E_t(\varepsilon) = \frac{2\,f_0\,(\varepsilon - \varepsilon_{pl})}{(\varepsilon_0 - \varepsilon_{pl})^2}

  At small compressive strains the initial unloading tangent can reach up to :math:`2 E_c`.

* **Reloading, return to envelope, and partial unloading:** a straight line from :math:`(\varepsilon_{ro}, f_{ro})` to the degraded common point :math:`(\varepsilon_{un}, f_{new})`, followed by a straight line back to the envelope at :math:`(\varepsilon_{re}, f_{\mathrm{env}}(\varepsilon_{re}))` (capped by :math:`f_{\mathrm{env}}(\varepsilon)` on steep envelopes). With :math:`f_{cp}` on the scaled Popovics curve :math:`(0.9\,f'_c, 0.9\,\varepsilon_c)` and :math:`\varepsilon_{ret} = \tfrac{1}{2}[\varepsilon_{un} + (0.00273 + 1.2651\,\varepsilon_{un}/\varepsilon_c)\varepsilon_c]`, partial unloading scales both the strength loss and return distance by :math:`d = ((\varepsilon_{un}-\varepsilon_{ro})/(\varepsilon_{un}-\varepsilon_{pl}))^2`:

  .. math::

     f_{new} = \min\!\big(f_{new,\mathrm{prev}},\; f_{un} - (f_{un} - f_{cp})\,d\big), \qquad
     \varepsilon_{re} = \max\!\big(\varepsilon_{re,\mathrm{prev}},\; \varepsilon_{un} + (\varepsilon_{ret} - \varepsilon_{un})\,d\big)

.. figure:: /_static/Concrete04/cyclic_rules.svg
   :align: center
   :width: 100%
   :alt: Points that define unloading, reloading, return to the envelope, and partial-unloading depth scaling

   Anatomy of the cyclic rules (unconfined concrete, unloading from :math:`\varepsilon_{un} = -4\text{‰}`): (a) complete unloading to :math:`(\varepsilon_{pl}, 0)`, linear reloading through :math:`(\varepsilon_{un}, f_{new})` on the :math:`0.9\,f'_c, 0.9\,\varepsilon_c` common-point curve, and return to :math:`(\varepsilon_{re}, f_{re})`; (b) partial unloading by 12% and 50%, showing how quadratic depth scaling prevents the negative reloading stiffness of the unmodified literal rule.

.. figure:: /_static/Concrete04/cyclic_inelastic_stiffness.svg
   :align: center
   :width: 100%
   :alt: Three-range inelastic strain, secant stiffness degradation, and hysteretic energy per stabilized cycle

   Cyclic degradation characteristics: (a) inelastic strain :math:`\varepsilon_{pl}` across the low, intermediate, and high-strain ranges (inset: continuity floor at :math:`\varepsilon_{35}`); (b) monotonic degradation of unloading (:math:`E_{su}/E_c`) and reloading (:math:`E_{src}/E_c`) secant stiffnesses up to :math:`10\,\varepsilon_c`, avoiding the high-strain rebound of Mander (1988); (c) hysteretic energy dissipated per stabilized full cycle, :math:`W_{\mathrm{loop}} = \tfrac{1}{6}\,f_{new}(\varepsilon_{un}-\varepsilon_{pl})`, compared with zero dissipation under ``KarsanJirsa``.

* **Tension:** starts at :math:`\varepsilon_{pl}`, not at zero strain, with reduced strength :math:`f_{ct}\max(0, 1 - \varepsilon_{pl}/\varepsilon_c)` and stiffness :math:`E_c\max(0, 1 - \varepsilon_{pl}/\varepsilon_c)`, vanishing for :math:`\varepsilon_{pl} \ge \varepsilon_c`. A crack is permanent while compression is unaffected.

  * ``et`` :math:`\le` ``fct/Ec`` (e.g. ``0``): the stress drops abruptly to zero at cracking, as in the paper.
  * ``et`` > ``fct/Ec``: exponential softening with ``et`` and ``beta``, measured from :math:`\varepsilon_{pl}`, with secant unloading/reloading back to :math:`(\varepsilon_{pl}, 0)`.

  With tension, use gradual softening in the verified stability window ``et = 0.001`` to ``0.002`` with ``beta = 0.05`` to ``0.15`` (default ``0.1``), keeping the initial post-cracking negative tangent moderate (:math:`|E_{t,\mathrm{soft}}| = |f_{ct}\ln\beta/(e_t - f_{ct}/E_c)| \le 10\ \mathrm{GPa}`) and the cutoff stress jump small (:math:`\beta f_{ct} \le 0.45\ \mathrm{MPa}`). Avoid three regimes that degrade Newton--Raphson convergence in force-based fiber elements: (i) brittle cracking (``et = 0``) on lightly reinforced members (:math:`\rho < 0.3\%`); (ii) overly steep post-cracking softening (e.g., ``et <= 0.0005`` or ``beta <= 0.01`` at ``et = 0.001``, giving :math:`|E_{t,\mathrm{soft}}| > 15\ \mathrm{GPa}`), which can induce section-level snap-back inside ``forceBeamColumn``; and (iii) large cutoff drops (``beta >= 0.30``), which increase step subdivisions. In earthquake analyses of lightly reinforced cantilever columns with one ``forceBeamColumn`` element (``fct`` = 2.2 MPa), where other algorithms and smaller steps were tried after ``Newton`` failed, 16 of 36 analyses stopped with ``et = 0``, 2 of 36 with ``et = 0.0005``, and none with ``et = 0.001`` or ``0.002``. Across a broader four-level structural verification suite (2,536 HPC simulations spanning fiber sections, regular and lightly reinforced cantilevers, 2- and 4-story cyclic frames, and 15 NRHA suites), ``et = 0.001, beta = 0.1`` achieved the highest strict pure-Newton completion rate of all tested concrete models (38/42 = 90.5%). If pure ``Newton`` stalls at a global P-:math:`\Delta` limit point or steep softening transition, escalate that step to ``NewtonLineSearch``, ``KrylovNewton``, or ``SecantNewton`` (or use regularized ``HingeRadau`` integration). These results depend on structural layout and reinforcement ratio, so verify convergence on your own model.

.. figure:: /_static/Concrete04/cyclic_tension.svg
   :align: center
   :width: 100%
   :alt: Tension with a sudden drop or softening, and tension after compression

   Confined concrete in tension, ``fct`` = 2.2 MPa: (a) brittle cracking and exponential softening with secant unloading/reloading; (b) tension after compression (:math:`e_t = 0`), starting at :math:`\varepsilon_{pl}` with progressively reduced strength.

Implementation notes, paper corrections, and limitations
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. list-table:: Corrections to misprints in Martinez-Rueda and Elnashai (1997)
   :header-rows: 1
   :widths: 12 42 46

   * - Equation
     - Printed in paper
     - Implemented correction
   * - Eq. (30)
     - Missing factor :math:`f_{un}` in numerator of Mander :math:`\varepsilon_{pl}`
     - :math:`\varepsilon_{pl} = \varepsilon_{un} - \dfrac{(\varepsilon_{un}+\varepsilon_a)f_{un}}{f_{un}+E_c\varepsilon_a}` (matching Eq. (8))
   * - Eq. (31)
     - :math:`(f_{cr}\varepsilon_{un} - |\varepsilon_f|)/(f_{cr} + f_{un})`
     - :math:`(|f_f|\varepsilon_{un} - |\varepsilon_f|f_{un})/(|f_f| + f_{un})` (line through focal point :math:`(\varepsilon_f, f_f)`)
   * - Eq. (32)
     - Denominator written with :math:`E_c(\varepsilon_{cr}\varepsilon_{pl,cr}) - f_{cr}`
     - :math:`E_c(\varepsilon_{cr} - \varepsilon_{pl,cr}) - f_{cr}` (dimensionally consistent)
   * - Eq. (41)
     - :math:`\varepsilon'_{re} = S_r\,\varepsilon_{un}`
     - :math:`\varepsilon'_{re} = S_r\,\varepsilon_c` (:math:`S_r` is a ratio to :math:`\varepsilon_c`)

* **Input constraints and trial-strain safety:** ``Ec`` must be strictly larger than ``fc/epsc`` (:math:`E_c|\varepsilon_c| > (1+10^{-6})|f_c|`), :math:`|\varepsilon_{cu}| \ge |\varepsilon_c|`, all values must be finite, ``fct >= 0``, and ``0 < beta <= 1`` when softening is active. Non-finite trial strains (``NaN`` or ``Inf``) passed to ``setTrialStrain()`` are rejected cleanly (reverting to the last committed state and returning ``-1``) for both cyclic rules.
* **Steep descending envelopes:** when ``Ec`` is close to ``fc/epsc`` (e.g., high-strength concrete with :math:`E_c/|f_c/\varepsilon_c| < 1.05`, :math:`r > 20`), the envelope drops steeply after the peak and :math:`f_{new}` of the paper is small. After complete unloading from the peak, the first reloading reaches :math:`0.90\,f'_c` for ``Ec = 2 fc/epsc``, :math:`0.84\,f'_c` for ``Ec = 1.11 fc/epsc``, :math:`0.22\,f'_c` for ``Ec = 1.021 fc/epsc``, and :math:`0.19\,f'_c` for ``Ec = 1.02 fc/epsc``. Whenever :math:`f_{new} < \tfrac{2}{3}f_{un}`, the work of the first degrading cycle is negative while total work since the virgin state stays positive and subsequent closed loops dissipate :math:`\tfrac{1}{6}f_{new}(\varepsilon_{un}-\varepsilon_{pl}) > 0`. Pair very steep envelopes (:math:`r > 20`) with ``NewtonLineSearch`` or ``HingeRadau`` integration in structural analyses.
* **Validation scope:** the implementation is verified against an independent Python reference, Figs. 4–5 of the paper, white-noise tests, the work of cycles with and without exponential tension softening, SeismoStruct ``con_ma`` (see below), and a four-level structural verification suite (2,536 HPC simulations across sections, cantilevers, 2- and 4-story cyclic frames, 15 NRHA suites, exact ``N-mm``/``kN-m``/``kip-in`` unit invariance to :math:`< 5.5\times 10^{-8}\%`, and PEER Lehman & Moehle Circular RC Column 415 up to :math:`\pm 5\%` drift including coupled ``ReinforcingSteel``). The quadratic partial-unloading factor is not calibrated with laboratory tests, and the response has not yet been compared with measured uniaxial cyclic concrete stress-strain curves.
* **Saved models:** ``et``, ``beta`` and the state of the cyclic rules are now saved with the model. ``Concrete04`` saved with :doc:`save` in an older version can be restored if it has no tension (``fct = 0``); it continues with the default rules, and the message ``FileDatastore::recvVector() - failed`` can be ignored for it. With tension, :doc:`restore` stops with an error, because older versions did not save ``et`` and ``beta``. This applies only to ``Concrete04``: the format of other objects in the database, such as load patterns, can also differ between versions.

Comparison with SeismoStruct (``con_ma``)
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The figure below compares ``Concrete04`` with ``'-cyclic', 'MartinezRueda'`` against the ``con_ma`` material of SeismoStruct 2027 over a 1500-step cyclic history (full and partial unloading, tension after compression, and strains up to :math:`4.5\,\varepsilon_c` for the unconfined and :math:`2.2\,\varepsilon_c` for the confined concrete) for unconfined (:math:`k = 1.0`: ``fc = -28.0 MPa``, ``epsc = -0.002``) and confined (:math:`k = 1.2`: ``fc = -33.6 MPa``, ``epsc = -0.004``) concrete with ``Ec = 24870 MPa``, ``fct = 2.2 MPa``, and ``et = 0``:

.. figure:: /_static/Concrete04/cyclic_seismostruct.svg
   :align: center
   :width: 100%
   :alt: Stress-strain and residual comparison of OpenSees Concrete04 -cyclic MartinezRueda and SeismoStruct con_ma

   Comparison of OpenSees ``Concrete04 -cyclic MartinezRueda`` and SeismoStruct ``con_ma`` (top) and step-by-step stress residuals :math:`\sigma_{\mathrm{OPS}} - \sigma_{\mathrm{SS}}` (bottom): (a) unconfined concrete (RMS :math:`0.33\ \mathrm{MPa}`, :math:`1.2\%\,f'_c`); (b) confined concrete (RMS :math:`0.41\ \mathrm{MPa}`, :math:`1.2\%\,f'_{cc}`).

The envelope, the unloading parabolas, the tensile stiffness before cracking, and the reloading lines after complete unloading agree to within 0.006 MPa (0.02 % of :math:`f'_c`). The unloading parabolas cover the intermediate range of :math:`\varepsilon_{pl}` for both concretes and the high range (:math:`\varepsilon_{un} > 2.5\,\varepsilon_c`) for the unconfined concrete. The low range (:math:`\varepsilon_{un} \le \varepsilon_{35}`) was not tested. There are three differences:

1. **Partial unloading:** OpenSees scales the loss of strength by :math:`d = \big((\varepsilon_{un}-\varepsilon_{ro})/(\varepsilon_{un}-\varepsilon_{pl})\big)^2`, SeismoStruct by the ratio of stresses :math:`d_{\sigma} = (f_{un}-f_{ro})/f_{un}`. Both are 1 after complete unloading, and both keep the reloading stiffness positive. The factor :math:`d` is kept in OpenSees because the tangent then does not jump at a very small reversal, and the first loop does not generate energy if :math:`f_{cp} > \tfrac{2}{3}f_{un}`. With :math:`d_{\sigma}` the work of the first loop is negative after a small unloading.
2. **Return to the envelope:** OpenSees follows Eq. (40) of the paper, the average of :math:`\varepsilon_{un}` and the Karsan-Jirsa strain :math:`\varepsilon'_{re} = (0.00273 + 1.2651\,\varepsilon_{un}/\varepsilon_c)\,\varepsilon_c`. The SeismoStruct results agree with

   .. math::

      \varepsilon_{re} = \frac{1}{2}\Big[\varepsilon_{un} + \big(\varepsilon'_{re} - \varepsilon_{un}\big)\,d_{\sigma} + \varepsilon_{int}\Big]

   where :math:`\varepsilon_{int}` is the strain at which the extended reloading line meets the envelope.
3. **After cracking:** with ``et = 0`` the stress in OpenSees drops to zero, as in the paper. In SeismoStruct it decreases linearly to zero over a strain of about :math:`2\times10^{-5}` in both examples, which have the same :math:`f_{ct}` and :math:`E_c`.

With these three rules of SeismoStruct in the Python model of the equations, the RMS difference decreases to about 0.001 MPa for both concretes, so they explain all visible differences. The rules of SeismoStruct were derived from its results, not from its source code. The strain history and the results of SeismoStruct are in `pull request 1933 <https://github.com/OpenSees/OpenSees/pull/1933>`__ (``tests/concrete04_seismostruct.csv``) and are part of its tests.

White noise
^^^^^^^^^^^

The material was tested with the strain histories of the `white-noise tests of OpenSees Digital <https://openseesdigital.com/white-noise/uniaxial/>`_ (M. H. Scott): cycles of increasing amplitude and a random history of 200 pulses in 5000 steps. The figure shows these histories for the two concretes of the comparison with SeismoStruct: ``Ec`` = 24870 MPa, ``fct`` = 2.2 MPa, ``et = 0``, and no crushing. The largest strain is :math:`3\,\varepsilon_c`. For the unconfined concrete this is 0.006, the same as in the tests of OpenSees Digital. Most of the positive strain range is not shown, because the stress there is zero after cracking.

.. figure:: /_static/Concrete04/cyclic_white_noise.svg
   :align: center
   :width: 100%
   :alt: Strain histories with increasing amplitudes and white noise, and the stress-strain response of unconfined and confined concrete in MPa

   Strain histories relative to the strain at peak stress of each concrete: (a) increasing amplitudes; (b) white noise (``seed = 298650``). Response with the default and the new rules: (c, d) unconfined concrete, ``fc`` = -28 MPa, ``epsc`` = -0.002; (e, f) confined concrete, ``fc`` = -33.6 MPa, ``epsc`` = -0.004.

With 50 random histories for each of these two concretes, and for each of nine other sets of input (with and without tension, softening, crushing, compressive mean strain, confined and high-strength concrete) the compiled C++ material class matched an independent Python implementation of the rules to round-off. Resetting, reverting to the last committed state, and saving and restoring the state did not change the response.

References
^^^^^^^^^^

* Mander, J. B., Priestley, M. J. N., and Park, R. (1988). Theoretical stress-strain model for confined concrete. *Journal of Structural Engineering*, ASCE, 114(8), 1804-1825.
* Popovics, S. (1973). A numerical approach to the complete stress strain curve for concrete. *Cement and Concrete Research*, 3(5), 583-599.
* Karsan, I. D., and Jirsa, J. O. (1969). Behavior of concrete under compressive loading. *Journal of the Structural Division*, ASCE, 95(ST12), 2543-2563.
* Martinez-Rueda, J. E., and Elnashai, A. S. (1997). Confined concrete model under cyclic load. *Materials and Structures*, 30(3), 139-147.
* Yankelevsky, D. Z., and Reinhardt, H. W. (1987). Model for cyclic compressive behavior of concrete. *Journal of Structural Engineering*, ASCE, 113(2), 228-239.

Updated by: **Marin Grubišić** (University of Osijek, GRIT Engineering, Osijek, Croatia; marin.grubisic@gfos.hr), January 2027.

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/Concrete04_Material_--_Popovics_Concrete_Material>`_
