.. include:: sub.txt

=================
 APDVFD Material
=================

.. warning::

   **Disabled.** Because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees by its developers. The command prints a message and fails, also in ``openseespy-grit`` (checked in version 3.8.7.1). The source code remains available. The page is kept for reference; its content follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/material/uniaxialMaterials/APDVFD.html>`__.

.. function:: uniaxialMaterial('APDVFD', matTag, K, G1, G2, Alpha, L, LC, DP, DG, N1, N2, DO1, DO2, DC, S, HP, HC, <LGap>, <NM, RelTol, AbsTol, MaxHalf>)
   :noindex:

   This command is used to construct a material for the hysteretic response (axial force and deformation) of an asynchronous parallel double-stage viscous fluid damper. The constitutive equations are solved with an adaptive iterative algorithm.

   ==================================   ====================================================================================================
   ``matTag`` |int|                     integer tag identifying material
   ``K`` |float|                        elastic stiffness of the linear spring that models the axial flexibility of the damper
                                        (brace and internal portion of the damper; usually 10\ :sup:`5` N/mm)
   ``G1`` |float|                       hydrodynamic viscosity at the primary piston
   ``G2`` |float|                       hydrodynamic viscosity at the secondary piston
   ``Alpha`` |float|                    velocity exponent
   ``L`` |float|                        total thickness of the piston (the same for both pistons)
   ``LC`` |float|                       thickness of the two ends of the secondary piston head, which have a smaller diameter than its middle
   ``DP`` |float|                       diameter of the piston (the same for both pistons)
   ``DG`` |float|                       diameter of the piston rod
   ``N1`` |float|                       number of circular orifices of the primary piston
   ``N2`` |float|                       number of circular orifices of the secondary piston
   ``DO1`` |float|                      diameter of the orifices of the primary piston
   ``DO2`` |float|                      diameter of the orifices of the secondary piston
   ``DC`` |float|                       inside diameter of the cylinder (the same for both cylinders)
   ``S`` |float|                        activation deformation of the second stage
   ``HP`` |float|                       height of the annular gap between the cylinder and the middle of the piston (not zero)
   ``HC`` |float|                       height of the annular gap between the cylinder and the two ends of the piston (not zero)
   ``LGap`` |float|                     gap length due to the pin tolerance (optional, default ``0``)
   ``NM`` |float|                       numerical algorithm (optional, default ``1``): 1 Dormand-Prince 54, 2 Adams-Bashforth-Moulton of
                                        6th order, 3 modified Rosenbrock triple
   ``RelTol`` |float|                   relative tolerance of the algorithm (optional, default ``1e-6``)
   ``AbsTol`` |float|                   absolute tolerance of the algorithm (optional, default ``1e-10``)
   ``MaxHalf`` |float|                  largest number of sub-step iterations in a step (optional, default ``15``)
   ==================================   ====================================================================================================

The command accepts 16, 17 or 21 values after the tag, so ``NM, RelTol, AbsTol, MaxHalf`` are given together and after ``LGap``.

.. figure:: /_static/APDVFD/APDVFD1.png
   :align: center

   Parameters of the damper

Example
^^^^^^^

Two tests used by the developers for comparison (any consistent units), with sinusoidal displacement at 0.02 Hz and amplitudes of 80 mm and 120 mm:

.. figure:: /_static/APDVFD/APDVFD2.png
   :align: center

   Parameters of the two tests

.. code-block:: python

   ops.uniaxialMaterial('APDVFD', 1, 300.0, 0.009, 0.009, 0.2238, 170.0, 25.0, 179.8, 90.0, 6, 6, 4.5, 5.0, 180.0, 20.0, 0.1, 0.5)
   ops.uniaxialMaterial('APDVFD', 2, 300.0, 0.013, 0.013, 0.1986, 170.0, 25.0, 179.8, 90.0, 6, 6, 4.5, 5.0, 180.0, 20.0, 0.1, 0.5)

.. figure:: /_static/APDVFD/APDVFD3.png
   :align: center

   Measured and simulated load-deformation curves

Code developed by: Linlin Xie, Cantian Yang, Haoxiang Wang, Aiqun Li (Beijing University of Civil Engineering and Architecture).

**References**

* Akcelyan, S., Lignos, D.G. and Hikino, T. (2018). Adaptive numerical method algorithms for nonlinear viscous and bilinear oil damper models subjected to dynamic loading. *Soil Dynamics and Earthquake Engineering*, 113, 488-502.
* Oohara, K. and Kasai, K. (2002). Time-history analysis models for nonlinear viscous dampers. *Structural Engineers World Congress (SEWC)*, Yokohama, T2-2-b-3 (in Japanese).
