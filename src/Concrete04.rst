.. include:: sub.txt

==================
 Concrete04
==================

.. function:: uniaxialMaterial('Concrete04', matTag, fc, epsc, epscu, Ec, <fct, et, <beta>>, <'-cyclic', rule>)
   :noindex:

   This command is used to construct a uniaxial Popovics concrete material object with degraded linear unloading/reloading stiffness according to the work of Karsan-Jirsa and tensile strength with exponential decay.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``fc`` |float|                        floating point values defining concrete
                                         compressive strength at 28 days (compression is negative)
   ``epsc`` |float|                        floating point values defining concrete strain at maximum strength
   ``epscu`` |float|                       floating point values defining concrete strain at crushing strength
   ``Ec`` |float|                        floating point values defining initial stiffness
   ``fct`` |float|                       floating point value defining the maximum tensile strength of concrete (optional)
   ``et`` |float|                        floating point value defining ultimate tensile strain of concrete (optional)
   ``beta`` |float|                      loating point value defining the exponential curve parameter to define the residual
                                         stress (as a factor of ft) at etu
   ``rule`` |str|                        unloading and reloading rules (optional): ``'KarsanJirsa'`` (default) or
                                         ``'MartinezRueda'``, see below
   ===================================   ===========================================================================

.. note::

   #. Compressive concrete parameters should be input as negative values.
   #. The envelope of the compressive stress-strain response is defined using the model proposed by Popovics (1973). If the user defines :math:`Ec = 57000*sqrt(|fcc|)` (in psi)' then the envelope curve is identical to proposed by Mander et al. (1988).
   #. Model Characteristic: For loading in compression, the envelope to the stress-strain curve follows the model proposed by Popovics (1973) until the concrete crushing strength is achieved and also for strains beyond that corresponding to the crushing strength. For unloading and reloading in compression, the Karsan-Jirsa model (1969) is used to determine the slope of the curve. For tensile loading, an exponential curve is used to define the envelope to the stress-strain curve. For unloading and reloading in tensile, the secant stiffness is used to define the path.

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

With ``'-cyclic', 'MartinezRueda'`` the material follows the unloading and reloading rules of Martinez-Rueda and Elnashai (1997) in compression and in tension. The model ``con_ma`` of SeismoStruct also refers to these rules, but the two programs have not been compared. Without the option the response of the material does not change.

.. code-block:: python

   # confined concrete, tension drops to zero after cracking (et = 0)
   ops.uniaxialMaterial('Concrete04', 1, -39.0, -0.005, -0.04, 27386.0, 2.2, 0.0, 0.1, '-cyclic', 'MartinezRueda')

.. figure:: /_static/Concrete04/cyclic_response.svg
   :align: center
   :width: 100%
   :alt: Stress and strain of unconfined and confined concrete with the default and the new cyclic rules

   Default rules (Karsan-Jirsa) and the rules of Martinez-Rueda and Elnashai for the same strain history, without tension: (a) unconfined; (b) confined concrete. The default rules unload and reload along the same line, so repeated cycles do not dissipate energy.

* **Envelope:** the same Popovics curve as without the option. The stress is zero, permanently, after ``epscu``. Use a large ``epscu`` if the concrete must not crush.
* **Unloading:** a parabola from the point of reversal to zero stress at the inelastic strain :math:`\varepsilon_{pl}`, where its slope is zero. At small strains the initial slope of the parabola is up to :math:`2E_c`.
* **Reloading:** a line to the reduced stress at the largest previous strain, then a line back to the envelope.
* **Tension:** starts at :math:`\varepsilon_{pl}`, not at zero strain, with the strength :math:`f_{ct}(1-\varepsilon_{pl}/\varepsilon_c)`, and vanishes for :math:`\varepsilon_{pl}\ge\varepsilon_c`. A crack is permanent.

  * ``et`` :math:`\le` ``fct/Ec``, e.g. 0: the stress drops to zero at cracking, as in the paper
  * ``et`` > ``fct/Ec``: exponential softening with ``et`` and ``beta``, measured from :math:`\varepsilon_{pl}`

* ``Ec`` must be larger than ``fc/epsc``, and all values must be finite.
* If ``Ec`` is close to ``fc/epsc``, the envelope is steep after the peak and the reduced stress of the paper is small. After complete unloading from the peak, the first reloading reaches 0.90 ``fc`` for ``Ec`` = 2 ``fc/epsc``, 0.84 ``fc`` for ``Ec`` = 1.11 ``fc/epsc``, but only 0.19 ``fc`` for ``Ec`` = 1.02 ``fc/epsc``. The loss is larger at strains beyond the peak.

.. figure:: /_static/Concrete04/cyclic_rules.svg
   :align: center
   :width: 100%
   :alt: Points that define unloading, reloading and the return to the envelope

   Points of the rules: (a) complete unloading to :math:`\varepsilon_{pl}` and reloading through :math:`f_{new}` to the envelope at :math:`\varepsilon_{re}`; (b) after a partial unloading to :math:`\varepsilon_{ro}` the loss of strength is smaller.

.. figure:: /_static/Concrete04/cyclic_tension.svg
   :align: center
   :width: 100%
   :alt: Tension with a sudden drop or softening, and tension after compression

   Confined concrete in tension, ``fct`` = 2.2 MPa: (a) sudden drop and softening, with unloading to the origin; (b) the strength decreases with the previous compressive strain, and tension starts at :math:`\varepsilon_{pl}`.

The implementation corrects misprints in equations (30), (31), (32) and (41) of the paper and differs from it in these points, which keep the reloading stiffness positive and the response insensitive to round-off:

#. After a partial unloading, the loss of strength and the distance to the point of return are multiplied by :math:`((\varepsilon_{un}-\varepsilon_{ro})/(\varepsilon_{un}-\varepsilon_{pl}))^2`, where reloading starts at :math:`\varepsilon_{ro}`. After complete unloading this is the rule of the paper.
#. :math:`\varepsilon_{pl}` never decreases, and is always computed from the envelope stress.
#. The line that returns to the envelope does not exceed the envelope.

The factor for partial unloading is not calibrated with tests, and the response has not been compared with measured cyclic stress-strain curves.

A model with this material that was saved with :doc:`save` in a version without this option, for example a released wheel, cannot be restored in a version with it, also with the default rules: :doc:`restore` stops with an error. The old files do not contain ``et`` and ``beta``.

White noise
^^^^^^^^^^^

The material was tested with the strain histories of the `white-noise tests of OpenSees Digital <https://openseesdigital.com/white-noise/uniaxial/>`_ (M. H. Scott): cycles of increasing amplitude and a random history of 200 pulses in 5000 steps. The material is the one used there, ``fc`` = 4 ksi, ``epsc`` = 0.002, ``Ec`` = 3600 ksi and no tension, with :math:`\varepsilon_y` = 0.0015.

.. figure:: /_static/Concrete04/cyclic_white_noise.svg
   :align: center
   :width: 100%
   :alt: Strain histories with increasing amplitudes and white noise, and the stress-strain response

   Strain histories (top) and response (bottom) with the default and the new rules: (a) increasing amplitudes; (b) white noise.

With 50 random histories for each of nine sets of input (with and without tension, softening, crushing, compressive mean strain, confined and high-strength concrete) the material class, compiled separately from OpenSees, gave the stress of an independent Python implementation of the rules to round-off. Resetting, reverting to the last committed state, and saving and restoring the state did not change the response.

Martinez-Rueda, J.E. and Elnashai, A.S. (1997). Confined concrete model under cyclic load. *Materials and Structures*, 30, 139-147.

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/Concrete04_Material_--_Popovics_Concrete_Material>`_
