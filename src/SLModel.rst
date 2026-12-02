.. include:: sub.txt

=========
 SLModel
=========

.. function:: uniaxialMaterial('SLModel', Mat_Tag, Dt, E, sigma_y, C, gamma, QInf, b, sigma_c0, epsilon_c0, Ed1, Ed2, sigma_dm, aSigma, aE, Lambda, c)
   :noindex:

   .. SLModel:

   SLModel Material
   ^^^^^^^^^^^^^^^^^^^^^^^^^

   This command is used to construct a material based on the Suzuki and Lignos model.

   ======================   ==========================================================
   ``matTag`` |int|         Integer tag identifying material (-)
   ``Dt`` |float|           Section slenderness D/t (-)
   ``E`` |float|            Young's modulus (MPa)
   ``sigma_y`` |float|      Initial yield stress (MPa)
   ``C`` |float|            Kinematic hardening parameter (MPa)
   ``gamma`` |float|        Saturation rate of kinematic hardening (-)
   ``QInf`` |float|         Isotropic hardening parameter (MPa)
   ``b`` |float|            Saturation rate of isotropic hardening (-)
   ``sigma_c0`` |float|     Initial capping stress (MPa)
   ``epsilon_c0`` |float|   Initial capping strain (-)
   ``Ed1`` |float|          First softening slope (MPa)
   ``Ed2`` |float|          Second softening slope (MPa)
   ``sigma_dm`` |float|     Stress at local buckling wave length stabilization (MPa)
   ``aSigma`` |float|       Cyclic deterioration parameter for yield stress (-)
   ``aE`` |float|           Cyclic deterioration parameter for unloading stiffness (-)
   ``Lambda`` |float|       Reference cumulative strain capacity (-)
   ``c`` |float|            Parameter defining the rate of cyclic deterioration (-)
   ======================   ==========================================================

.. note::

   The stresses and strains model parameters (for both tension and compression) should be specified as positive values.
   
   (-) means that the parameter is unitless

* Suzuki, Y., Lignos, D. G. (2020). "Fiber-based hysteretic model for simulating strength and stiffness deterioration of steel hollow structural section columns under cyclic loading." Earthquake Engineering & Structural Dynamics 49 (15): 1702-20. https://doi.org/10.1002/eqe.3324.

.. figure:: /_static/SLModel/SLModel.jpg
    :align: center
    :figclass: align-center

    SLModel monotonic and cyclic curves

.. figure:: /_static/SLModel/SLModel_sample_responses_validations.jpg
    :align: center
    :figclass: align-center

    SLModel sample responses and validations
    
.. figure:: /_static/SLModel/SLModel_beamColumn_validations.jpg
    :align: center
    :figclass: align-center

    SLModel validation within a beam-column element

Example
^^^^^^^

The following code is used to construct a SLModel material using SI units.

.. code-block:: python

   Dt = 25.          # (-)
   E = 200000        # (MPa)
   sigma_y = 325.    # (MPa)
   C = 4200.         # (MPa)
   gamma = 19.       # (-)
   QInf = 68.1       # (MPa)
   b = 14.1          # (-)
   sigma_c0 = 399.6  # (MPa)
   epsilon_c0 = 0.0132  # (-)
   Ed1 = -4330.7     # (MPa)
   Ed2 = -543.4      # (MPa)
   sigma_dm = 249.1  # (MPa)
   aSigma = 0.043    # (-)
   aE = 0.021        # (-)
   Lambda = 0.83     # (-)
   c = 1.            # (-)

   ops.uniaxialMaterial('SLModel', 1, Dt, E, sigma_y, C, gamma, QInf, b, sigma_c0, epsilon_c0, Ed1, Ed2, sigma_dm, aSigma, aE, Lambda, c)

For code inquires or bug reporting, please contact: 
- Diego Heredia, Ecole Polytechnique Federale Lausanne (EPFL), e-mail: diego.herediarosa@epfl.ch

For more information visit: https://www.epfl.ch/labs/resslab/ 
