.. include:: sub.txt

===================================
Unit Systems (``openseespy.units``)
===================================

OpenSees is unit-agnostic: every floating-point input (coordinates, elastic
moduli, forces, masses, gravity, time) must be expressed in a mutually
consistent set of units. The built-in :mod:`openseespy.units` package bundled
with ``openseespy-grit`` provides exact, algebraically derived unit systems
inspired by Xara, expanded with direct European / Eurocode bases commonly used
in Croatia and across the EU.

Every unit system is generated from three exact SI base scales
:math:`(L_0, F_0, T_0)` (base length in meters, base force in newtons, base
time in seconds). Derived base scales follow directly from physical laws:

.. math::

   M_0 = \frac{F_0 T_0^2}{L_0}, \qquad
   P_0 = \frac{F_0}{L_0^2}, \qquad
   E_0 = F_0 L_0, \qquad
   \rho_0 = \frac{M_0}{L_0^3}, \qquad
   \gamma_0 = \frac{F_0}{L_0^3}, \qquad
   g = \frac{9.80665}{L_0 / T_0^2}

This guarantees full double-precision consistency for Newton's second law
(:math:`F = m a`), stress (:math:`\sigma = F / A`), energy/moment
(:math:`M = F L`), mass density, and unit weight across every unit system.


Quick Start (Eurocode / EU)
===========================

For typical frame, bridge, and seismic building models in **kN, m, s**
(Eurocode structural base):

.. code-block:: python

   import openseespy.opensees as ops
   from openseespy.units.kN_m import (
       m, cm, mm, kN, MPa, GPa, kNm, kN_m, kN_m3, t, kg, kg_m3, s, g
   )

   # Concrete C30/37 (EN 1992-1-1)
   Ec = 33.0 * GPa       # 3.3e7 kPa
   fck = 30.0 * MPa      # 3.0e4 kPa
   rho = 2500.0 * kg_m3  # 2.5 t/m^3

   # Column geometry and tip load
   L = 4.0 * m
   b, h = 30.0 * cm, 50.0 * cm
   A = b * h
   Iz = b * h**3 / 12.0
   P = 50.0 * kN

For 2D/3D continuum, STKO, and Abaqus-style models in **N, mm, s** (where
stress is directly in MPa and mass is in metric tonnes):

.. code-block:: python

   from openseespy.units.N_mm import (
       m, mm, N, kN, MPa, GPa, t, kg, kg_m3, s, g
   )

   Ec = 33.0 * GPa       # 33000.0 MPa
   fck = 30.0 * MPa      # 30.0 MPa
   rho = 2500.0 * kg_m3  # 2.5e-9 t/mm^3
   g_val = 1.0 * g       # 9806.65 mm/s^2

You can also access any system through module attributes or dynamically by
name:

.. code-block:: python

   import openseespy.units as units

   E1 = 210.0 * units.kN_m.GPa
   E2 = 210.0 * units.N_mm.GPa

   u = units.get_system("eurocode")
   fy = 500.0 * u.MPa


Built-in Unit Systems
=====================

European / Eurocode and SI Bases
--------------------------------

.. list-table::
   :header-rows: 1
   :widths: 16 14 14 14 16 26

   * - Module / Name
     - Length (:math:`L_0`)
     - Force (:math:`F_0`)
     - Mass (:math:`M_0`)
     - Stress (:math:`P_0`)
     - Typical Engineering Use
   * - ``kN_m`` (aliases: ``eurocode``, ``kN_m_s``, ``ec``)
     - ``1 m``
     - ``1 kN``
     - ``1 t`` (1000 kg)
     - ``1 kPa`` (kN/m\ :sup:`2`)
     - Eurocode frames, buildings, bridges, seismic Pushover / NTHA
   * - ``N_mm`` (alias: ``N_mm_s``)
     - ``1 mm``
     - ``1 N``
     - ``1 t`` (1000 kg)
     - ``1 MPa`` (N/mm\ :sup:`2`)
     - Continuum 2D/3D solids, shells, STKO / Abaqus models, steel connections
   * - ``kN_mm`` (alias: ``kN_mm_s``)
     - ``1 mm``
     - ``1 kN``
     - ``1000 t``
     - ``1 GPa`` (kN/mm\ :sup:`2`)
     - Millimeter models with forces in kN
   * - ``kN_cm`` (alias: ``kN_cm_s``)
     - ``1 cm``
     - ``1 kN``
     - ``100 t``
     - ``1 kN/cm^2`` (10 MPa)
     - Traditional European RC cross-section and geotechnical models
   * - ``MN_m`` (alias: ``MN_m_s``)
     - ``1 m``
     - ``1 MN``
     - ``1000 t``
     - ``1 MPa`` (MN/m\ :sup:`2`)
     - Large bridges, dams, nuclear and geotechnical structures
   * - ``si`` / ``mks``
     - ``1 m``
     - ``1 N``
     - ``1 kg``
     - ``1 Pa`` (N/m\ :sup:`2`)
     - Pure SI base system (physics, acoustics, wave propagation)
   * - ``cgs``
     - ``1 cm``
     - ``1 dyn``
     - ``1 g``
     - ``1 Ba`` (0.1 Pa)
     - CGS scientific system


US / Imperial Bases (Xara-Compatible)
-------------------------------------

.. list-table::
   :header-rows: 1
   :widths: 16 14 14 16 14 26

   * - Module / Name
     - Length (:math:`L_0`)
     - Force (:math:`F_0`)
     - Mass (:math:`M_0`)
     - Stress (:math:`P_0`)
     - Typical Engineering Use
   * - ``fps`` (aliases: ``english``, ``fas``)
     - ``1 ft``
     - ``1 lbf``
     - ``1 slug``
     - ``1 psf``
     - Foot-pound-second models
   * - ``ips`` (alias: ``ias``)
     - ``1 in``
     - ``1 lbf``
     - ``1 lbf*s^2/in``
     - ``1 psi``
     - Inch-pound-second models
   * - ``fks``
     - ``1 ft``
     - ``1 kip``
     - ``1 kip*s^2/ft``
     - ``1 ksf``
     - Foot-kip-second models
   * - ``iks``
     - ``1 in``
     - ``1 kip``
     - ``1 kip*s^2/in``
     - ``1 ksi``
     - Standard US seismic structural models (kip, in, s)


Numerical Quick Reference for Eurocode Bases
============================================

.. list-table::
   :header-rows: 1
   :widths: 22 18 18 18

   * - Quantity
     - ``kN_m`` (kN, m, s)
     - ``N_mm`` (N, mm, s)
     - ``si`` (N, m, s)
   * - ``1 * m``
     - ``1.0``
     - ``1000.0``
     - ``1.0``
   * - ``1 * mm``
     - ``0.001``
     - ``1.0``
     - ``0.001``
   * - ``1 * kN``
     - ``1.0``
     - ``1000.0``
     - ``1000.0``
   * - ``1 * MPa`` (``N_mm2``)
     - ``1000.0``
     - ``1.0``
     - ``1.0e6``
   * - ``1 * GPa``
     - ``1.0e6``
     - ``1000.0``
     - ``1.0e9``
   * - ``1 * t`` (metric tonne)
     - ``1.0``
     - ``1.0``
     - ``1000.0``
   * - ``2500 * kg_m3`` (RC density)
     - ``2.5``
     - ``2.5e-9``
     - ``2500.0``
   * - ``7850 * kg_m3`` (steel density)
     - ``7.85``
     - ``7.85e-9``
     - ``7850.0``
   * - ``25 * kN_m3`` (RC unit weight)
     - ``25.0``
     - ``2.5e-5``
     - ``25000.0``
   * - ``1 * g`` (standard gravity)
     - ``9.80665``
     - ``9806.65``
     - ``9.80665``


Available Unit Symbols
======================

Every system module exposes the same complete set of :class:`Dimension`
constants (which subclass Python ``float``, so they can be passed directly to
any OpenSeesPy C++ command and also scale lists and tuples):

* **Length:** ``mm``, ``cm``, ``dm``, ``m``, ``km``, ``inch`` (``in_``), ``ft``, ``yd``, ``mi``
* **Area:** ``mm2``, ``cm2``, ``dm2``, ``m2``, ``km2``, ``in2``, ``ft2``, ``yd2``, ``mi2``
* **Volume:** ``mm3``, ``cm3``, ``dm3``, ``m3``, ``km3``, ``in3``, ``ft3``, ``yd3``, ``mi3``
* **Second moment of area:** ``mm4``, ``cm4``, ``m4``, ``in4``, ``ft4``
* **Angle:** ``pi``, ``rad``, ``deg``, ``arcmin``, ``arcsec``
* **Time & frequency:** ``ms``, ``s`` (``sec``), ``min`` (``minute``), ``hr``, ``day``, ``wk``, ``yr``, ``Hz``, ``kHz``, ``radps``, ``rpm``
* **Force:** ``N``, ``kN``, ``MN``, ``GN``, ``dyn``, ``pdl``, ``lbf``, ``kip``, ``kgf``, ``tf``
* **Moment / energy:** ``Nm``, ``kNm``, ``MNm``, ``Nmm``, ``kNmm``, ``J``, ``kJ``, ``MJ``, ``lbfft``, ``lbfin``, ``kipft``, ``kipin``
* **Mass:** ``mg``, ``gm``, ``kg``, ``t`` (``tonne``, ``Mg``), ``lbm``, ``slug``, ``oz``
* **Mass density:** ``kg_m3``, ``t_m3``, ``t_mm3``, ``g_cm3``
* **Stress / modulus:** ``Pa``, ``kPa``, ``MPa``, ``GPa``, ``N_mm2``, ``kN_cm2``, ``kN_m2``, ``N_m2``, ``bar``, ``atm``, ``torr``, ``psi``, ``ksi``, ``psf``, ``ksf``
* **Line load / spring stiffness:** ``N_m``, ``kN_m``, ``MN_m``, ``N_mm``, ``kN_mm``, ``kN_cm``, ``lbf_ft``, ``kip_ft``, ``lbf_in``, ``kip_in``
* **Unit weight:** ``N_m3``, ``kN_m3``, ``N_mm3``, ``pcf``, ``pci``, ``kcf``
* **Velocity:** ``mmps``, ``cmps``, ``mps``, ``kps``, ``ips``, ``fps``, ``yps``, ``mph``, ``kmh``
* **Acceleration:** ``mmps2``, ``cmps2``, ``mps2``, ``kps2``, ``ips2``, ``fps2``, ``yps2``, ``g`` (``gravity``), ``gal``, ``mgal``, ``mg_acc``


Helper Functions & Sequence Scaling
===================================

``Dimension`` sequence scaling
------------------------------

Because each unit symbol is a :class:`Dimension` (subclass of ``float``), it
can scale Python lists, tuples, and nested coordinate lists directly:

.. code-block:: python

   from openseespy.units.N_mm import m, mm

   story_elevations = [0.0, 3.6, 6.8, 10.0] * m
   # [0.0, 3600.0, 6800.0, 10000.0]

``spacing(step, justification='l')``
------------------------------------

Generates evenly spaced grid coordinates using Xara's ``@`` operator syntax
(``'l'`` / ``'left'``, ``'c'`` / ``'centered'``, ``'r'`` / ``'right'``):

.. code-block:: python

   from openseespy.units.kN_m import m, spacing

   grid_x = 4 @ spacing(6.0 * m, "c")   # [-12.0, -6.0, 0.0, 6.0, 12.0]
   grid_y = 3 @ spacing(5.0 * m, "l")   # [0.0, 5.0, 10.0, 15.0]

``convert(value, from_unit, to_unit)`` & ``dim(spec)``
------------------------------------------------------

.. code-block:: python

   from openseespy.units.kN_m import convert, kN, MN, MPa, kPa
   from openseespy.units.fps import dim

   print(convert(250.0, kN, MN))        # 0.25
   print(convert(30.0, MPa, kPa))       # 30000.0
   print(dim("12-6"))                   # 12.5 ft in fps

CLI Inspection
--------------

You can inspect all available unit systems or print the scale factors of a
specific system directly from the command line:

.. code-block:: bash

   python -m openseespy.units
   python -m openseespy.units kN_m
   python -m openseespy.units N_mm


Complete OpenSeesPy Example (Unit-Invariant Analysis)
=====================================================

The same physical Eurocode 2 cantilever column can be analyzed in any unit
system by changing only a single import line; dividing output responses by
``mm``, ``kNm``, and ``s`` recovers identical physical quantities:

.. code-block:: python

   import math
   import openseespy.opensees as ops
   from openseespy.units.kN_m import m, cm, mm, kN, kNm, GPa, t, s
   # Switch to continuum N-mm-s by replacing only the line above with:
   # from openseespy.units.N_mm import m, cm, mm, kN, kNm, GPa, t, s

   L = 4.0 * m
   b, h = 30.0 * cm, 50.0 * cm
   A = b * h
   Iz = b * h**3 / 12.0
   E = 33.0 * GPa
   M_tip = 12.0 * t
   P_tip = 50.0 * kN

   ops.wipe()
   ops.model("basic", "-ndm", 2, "-ndf", 3)
   ops.node(1, 0.0, 0.0)
   ops.node(2, 0.0, L)
   ops.fix(1, 1, 1, 1)
   ops.mass(2, M_tip, 0.0, 0.0)

   ops.geomTransf("Linear", 1)
   ops.element("elasticBeamColumn", 1, 1, 2, A, E, Iz, 1)

   # Fundamental period
   lam = ops.eigen("-fullGenLapack", 1)[0]
   T1 = (2.0 * math.pi / math.sqrt(lam)) / s

   # Static lateral push
   ops.timeSeries("Linear", 1)
   ops.pattern("Plain", 1, 1)
   ops.load(2, P_tip, 0.0, 0.0)

   ops.system("BandGeneral")
   ops.numberer("Plain")
   ops.constraints("Plain")
   ops.integrator("LoadControl", 1.0)
   ops.algorithm("Linear")
   ops.analysis("Static")
   ops.analyze(1)
   ops.reactions()

   print(f"Tip deflection : {ops.nodeDisp(2, 1) / mm:.4f} mm")
   print(f"Base moment    : {abs(ops.nodeReaction(1, 3)) / kNm:.4f} kNm")
   print(f"Period T1      : {T1:.4f} s")
   ops.wipe()
