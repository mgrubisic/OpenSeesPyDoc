.. include:: sub.txt

=================
 APDFMD Material
=================

.. warning::

   **Disabled.** Because of known issues and unreliable results, this material has been temporarily removed from the compiled versions of OpenSees by its developers. The command prints a message and fails, also in ``openseespy-grit`` (checked in version 3.8.7.1). The source code remains available. The page is kept for reference; its content follows the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/material/uniaxialMaterials/APDFMD.html>`__.

.. function:: uniaxialMaterial('APDFMD', matTag, fy1, E1, ad2, fy2, E2, a2, n2)
   :noindex:

   This command is used to construct a material for the hysteretic response of an asynchronous parallel double-stage friction-metallic damper. The damper has a frictional sub-damper, a metallic sub-damper and an activation system. In the first stage only the frictional sub-damper works; the metallic one is activated when the deformation reaches ``ad2``.

   ==================================   ====================================================================================================
   ``matTag`` |int|                     integer tag identifying material
   ``fy1`` |float|                      yield load of the frictional sub-damper
   ``E1`` |float|                       initial stiffness of the frictional sub-damper
   ``ad2`` |float|                      activation deformation of the metallic sub-damper
   ``fy2`` |float|                      yield load of the metallic sub-damper
   ``E2`` |float|                       initial stiffness of the metallic sub-damper
   ``a2`` |float|                       parameter of the nonlinear behavior of the metallic sub-damper
   ``n2`` |float|                       parameter of the transition from the elastic to the plastic branch of the metallic sub-damper
   ==================================   ====================================================================================================

.. figure:: /_static/APDFMD/APDFMD1.png
   :align: center

   Working principle of the damper

Example
^^^^^^^

Three tests used by the developers for comparison, with the parameters in the table (any consistent units):

.. figure:: /_static/APDFMD/APDFMD2.png
   :align: center

   Parameters of the three tests

.. code-block:: python

   ops.uniaxialMaterial('APDFMD', 1, 210.0, 140.0, 45.0, 70.0, 23.33, 0.5, 15.0)
   ops.uniaxialMaterial('APDFMD', 2, 200.0, 172.0, 3.5, 75.0, 16.66, 0.5, 15.0)
   ops.uniaxialMaterial('APDFMD', 3, 210.0, 300.0, 9.5, 70.0, 23.33, 0.5, 15.0)

.. note::

   The parameters are those of the commands on the official page. ``E1`` of the third test differs from the table (300 and 130).

.. figure:: /_static/APDFMD/APDFMD3.png
   :align: center

   Measured and simulated load-deformation curves

Code developed by: Linlin Xie, Cantian Yang, Bingyan Liu, Aiqun Li (Beijing University of Civil Engineering and Architecture).

**References**

* Segal, F. and Val, D.V. (2006). Energy evaluation for Ramberg-Osgood hysteretic model. *Journal of Engineering Mechanics*, 132(9), 907-913.
