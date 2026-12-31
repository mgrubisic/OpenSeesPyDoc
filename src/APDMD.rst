.. include:: sub.txt

================
 APDMD Material
================

.. warning::

   **Disabled.** Because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees by its developers. The command prints a message and fails, also in ``openseespy-grit`` (checked in version 3.8.7.1). The source code remains available. The page is kept for reference; its content follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/material/uniaxialMaterials/APDMD.html>`__.

.. function:: uniaxialMaterial('APDMD', matTag, fy1, E1, ad2, fy2, E2, b1, b2, a1, n1, a2, n2)
   :noindex:

   This command is used to construct a material for the hysteretic response of an asynchronous parallel double-stage metallic damper. The damper has two sub-dampers and an activation system. In the first stage only the first sub-damper works; the second one is activated when the deformation reaches ``ad2``.

   ==================================   ====================================================================================================
   ``matTag`` |int|                     integer tag identifying material
   ``fy1`` |float|                      yield load of the first sub-damper
   ``E1`` |float|                       initial stiffness of the first sub-damper
   ``ad2`` |float|                      activation deformation of the second sub-damper
   ``fy2`` |float|                      yield load of the second sub-damper
   ``E2`` |float|                       initial stiffness of the second sub-damper
   ``b1`` |float|                       ratio of post-yield to initial stiffness of the first sub-damper
   ``b2`` |float|                       ratio of post-yield to initial stiffness of the second sub-damper
   ``a1`` |float|                       parameter of the nonlinear behavior of the first sub-damper
   ``n1`` |float|                       parameter of the transition from the elastic to the plastic branch of the first sub-damper
   ``a2`` |float|                       parameter of the nonlinear behavior of the second sub-damper
   ``n2`` |float|                       parameter of the transition from the elastic to the plastic branch of the second sub-damper
   ==================================   ====================================================================================================

.. figure:: /_static/APDMD/APDMD1.png
   :align: center

   Working principle of the damper

Values of the shape parameters recommended by the developers:

   ====================================================================   ========   ========   ========   ========
   Damper                                                                 ``a1``     ``n1``     ``a2``     ``n2``
   ====================================================================   ========   ========   ========   ========
   parallel double-stage yielding buckling restrained brace (PDYBRB)      1          10         2          4
   parallel double-stage crawler-track-shaped shear damper (PDCSD)        0.5        10         1          15
   parallel double-stage shear panel damper (PDSPD)                       1          15         0.5        10
   ====================================================================   ========   ========   ========   ========

Examples
^^^^^^^^

Two tests of each type of damper, used by the developers for comparison (any consistent units).

.. figure:: /_static/APDMD/APDMD2.png
   :align: center

   Parameters of the six tests

.. note::

   The parameters below are those of the commands on the official page. Two of them differ from the table: ``fy2`` of the second PDYBRB test (659 and 1257) and ``b2`` of the second PDSPD test (0.133 and -0.148).

PDYBRB:

.. code-block:: python

   ops.uniaxialMaterial('APDMD', 1, 371.0, 180.0, 12.0, 742.0, 406.0, 0.045, 0.041, 1.0, 10.0, 2.0, 4.0)
   ops.uniaxialMaterial('APDMD', 2, 479.0, 230.0, 15.8, 659.0, 355.0, 0.033, 0.043, 1.0, 10.0, 2.0, 4.0)

.. figure:: /_static/APDMD/APDMD3.png
   :align: center

   Measured and simulated load-deformation curves, PDYBRB

PDCSD:

.. code-block:: python

   ops.uniaxialMaterial('APDMD', 3, 18.0, 2.0, 27.0, 10.55, 1.21, 0.083, 0.033, 0.5, 10.0, 1.0, 15.0)
   ops.uniaxialMaterial('APDMD', 4, 23.0, 3.24, 20.0, 17.48, 3.57, 0.095, -0.050, 0.5, 10.0, 1.0, 15.0)

.. figure:: /_static/APDMD/APDMD4.png
   :align: center

   Measured and simulated load-deformation curves, PDCSD

PDSPD:

.. code-block:: python

   ops.uniaxialMaterial('APDMD', 5, 200.0, 281.69, 4.5, 87.05, 29.02, 0.019, -0.031, 1.0, 15.0, 0.5, 10.0)
   ops.uniaxialMaterial('APDMD', 6, 175.0, 97.22, 3.6, 58.18, 13.82, 0.046, 0.133, 1.0, 15.0, 0.5, 10.0)

.. figure:: /_static/APDMD/APDMD5.png
   :align: center

   Measured and simulated load-deformation curves, PDSPD

Code developed by: Linlin Xie, Cantian Yang, Bingyan Liu, Aiqun Li (Beijing University of Civil Engineering and Architecture).

**References**

* Yang, C., Xie, L., An, N., Li, A., Liu, Q. and Wang, X. (2023). Development of a novel parallel double-stage yielding buckling restrained brace: Theoretical, experimental, and numerical investigations. *Journal of Building Engineering*, 68, 106089.
* Yang, C., Xie, L., Liu, Q., Li, A., Wang, X. and Liu, Q. (2024). Experimental and numerical investigations of a novel parallel double-stage crawler-track-shaped shear damper. *Thin-Walled Structures*, 195, 111428.
* Segal, F. and Val, D.V. (2006). Energy evaluation for Ramberg-Osgood hysteretic model. *Journal of Engineering Mechanics*, 132(9), 907-913.
