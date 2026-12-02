.. include:: sub.txt

=================
 NDTest Examples
=================

This document provides comprehensive examples of using the NDTest command for testing nDMaterial objects in OpenSees.

Basic Material Testing Example
------------------------------

.. code-block:: python

   # =============================================
   # Example 1: Basic Elastic Material Test
   # =============================================

   import openseespy.opensees as ops

   # Create an elastic isotropic material
   # E = 200 GPa, ν = 0.3
   ops.nDMaterial("ElasticIsotropic", 1, 200000, 0.3)

   print("=== Elastic Material Test ===")
   print("Material Properties:")
   print("  E = 200 GPa")
   print("  ν = 0.3")
   print("")

   # Test 1: Uniaxial tension
   print("Test 1: Uniaxial Tension")
   strain = 0.001
   ops.NDTest("SetStrain", 1, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
   stresses = ops.NDTest("GetStress", 1)
   stress11 = stresses[0]
   print(f"  Applied strain: {strain}")
   print(f"  Resulting stress σ₁₁: {stress11} MPa")
   print(f"  Expected stress: {200000 * strain} MPa")
   print("")

   # Test 2: Get tangent stiffness
   print("Test 2: Tangent Stiffness")
   tangent = ops.NDTest("GetTangentStiffness", 1)
   C11 = tangent[0]
   C12 = tangent[1]
   print(f"  C₁₁: {C11} MPa")
   print(f"  C₁₂: {C12} MPa")
   print(f"  Expected C₁₁: {200000} MPa")
   print(f"  Expected C₁₂: {200000 * 0.3 / (1 - 0.3)} MPa")
   print("")

   # Commit the state
   ops.NDTest("CommitState", 1)

Plasticity Material Testing
---------------------------

.. code-block:: python

   # =============================================
   # Example 2: J2 Plasticity Material Test
   # =============================================

   import openseespy.opensees as ops

   # Create J2 plasticity material
   # E = 200 GPa, ν = 0.3, yield stress = 300 MPa
   ops.nDMaterial("J2Plasticity", 2, 200000, 0.3, 0.001, 300, 20.0, 0.0)

   print("=== J2 Plasticity Test ===")
   print("Material Properties:")
   print("  E = 200 GPa, ν = 0.3")
   print("  Yield stress = 300 MPa")
   print("  Isotropic hardening = 20.0 MPa")
   print("")

   # Monotonic loading beyond yield
   print("Monotonic Loading Test:")
   max_strain = 0.005
   num_steps = 50

   with open("j2_test_output.txt", "w") as f:
       f.write("strain stress11\n")

       for i in range(num_steps + 1):
           strain = max_strain * i / num_steps
           ops.NDTest("SetStrain", 2, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
           stresses = ops.NDTest("GetStress", 2)
           stress11 = stresses[0]
           f.write(f"{strain} {stress11}\n")

           if i % 10 == 0:
               print(f"  Step {i}: ε = {strain}, σ₁₁ = {stress11} MPa")

   print("Results saved to j2_test_output.txt")
   print("")

   # Cyclic loading test
   print("Cyclic Loading Test:")
   cycles = 3
   amplitude = 0.003

   for cycle in range(1, cycles + 1):
       print(f"  Cycle {cycle}:")

       # Loading
       for i in range(21):
           strain = amplitude * i / 20
           ops.NDTest("SetStrain", 2, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
           ops.NDTest("CommitState", 2)

       # Unloading
       for i in range(20, -1, -1):
           strain = amplitude * i / 20
           ops.NDTest("SetStrain", 2, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
           ops.NDTest("CommitState", 2)

       stresses = ops.NDTest("GetStress", 2)
       print(f"    Final stress: {stresses[0]} MPa")

Advanced Parameter Study
------------------------

.. code-block:: python

   # =============================================
   # Example 3: Parameter Study with NDTest
   # =============================================

   import openseespy.opensees as ops

   # Base material properties
   E_base = 30000
   nu_values = [0.15, 0.20, 0.25, 0.30, 0.35, 0.40]
   test_strain = 0.001

   print("=== Poisson's Ratio Effect Study ===")
   print(f"Applied strain: {test_strain}")
   print("")

   # Results file
   with open("poisson_study.txt", "w") as f:
       f.write("poisson_ratio lateral_strain axial_stress\n")

       for nu in nu_values:
           # Create material with specific Poisson's ratio
           ops.nDMaterial("ElasticIsotropic", 10, E_base, nu)

           # Apply uniaxial strain
           ops.NDTest("SetStrain", 10, test_strain, 0.0, 0.0, 0.0, 0.0, 0.0)

           # Get results
           strains = ops.NDTest("GetStrain", 10)
           stresses = ops.NDTest("GetStress", 10)

           lateral_strain = strains[1]
           axial_stress = stresses[0]

           f.write(f"{nu} {lateral_strain} {axial_stress}\n")

           print(f"ν = {nu}:")
           print(f"  Lateral strain ε₂₂: {lateral_strain}")
           print(f"  Expected: {-nu * test_strain}")
           print(f"  Axial stress σ₁₁: {axial_stress} MPa")
           print("")

           ops.NDTest("CommitState", 10)

   print("Parameter study results saved to poisson_study.txt")

Shear Testing Example
---------------------

.. code-block:: python

   # =============================================
   # Example 4: Pure Shear Test
   # =============================================

   import openseespy.opensees as ops

   # Create material
   ops.nDMaterial("ElasticIsotropic", 4, 70000, 0.2)

   print("=== Pure Shear Test ===")
   print("Material: Concrete-like (E = 70 GPa, ν = 0.2)")
   print("")

   # Apply pure shear strain γ₁₂
   shear_strain = 0.002
   ops.NDTest("SetStrain", 4, 0.0, 0.0, 0.0, shear_strain, 0.0, 0.0)

   # Get results
   strains = ops.NDTest("GetStrain", 4)
   stresses = ops.NDTest("GetStress", 4)

   shear_stress = stresses[3]
   shear_modulus = shear_stress / shear_strain

   print(f"Applied shear strain γ₁₂: {shear_strain}")
   print(f"Resulting shear stress τ₁₂: {shear_stress} MPa")
   print(f"Calculated shear modulus G: {shear_modulus} MPa")
   print(f"Expected shear modulus: {70000 / (2 * (1 + 0.2))} MPa")
   print("")

   # Test with multiple shear components
   print("Multiple Shear Components Test:")
   ops.NDTest("SetStrain", 4, 0.0, 0.0, 0.0, 0.001, 0.0015, 0.0008)
   stresses = ops.NDTest("GetStress", 4)
   print(f"  τ₁₂ = {stresses[3]} MPa")
   print(f"  τ₂₃ = {stresses[4]} MPa")
   print(f"  τ₃₁ = {stresses[5]} MPa")

   ops.NDTest("CommitState", 4)

Custom Response Testing
-----------------------

.. code-block:: python

   # =============================================
   # Example 5: Custom Material Responses
   # =============================================

   import openseespy.opensees as ops

   # Create a material with custom responses
   ops.nDMaterial("J2Plasticity", 5, 200000, 0.3, 0.001, 300, 20.0, 0.0)

   print("=== Custom Response Testing ===")

   # Apply plastic deformation
   ops.NDTest("SetStrain", 5, 0.002, 0.0, 0.0, 0.0, 0.0, 0.0)
   ops.NDTest("CommitState", 5)

   # Get custom responses
   print("Available custom responses:")

   # Try to get plastic strain, backstress and yield function value (if supported)
   for name, label in [("plasticStrain", "Plastic strain"),
                       ("backstress", "Backstress"),
                       ("yieldFunction", "Yield function value")]:
       try:
           value = ops.NDTest("GetResponse", 5, name)
           print(f"  {label}: {value}")
       except Exception:
           print(f"  {name} response not available")

   print("")
   print("Basic responses always available:")
   stress = ops.NDTest("GetResponse", 5, "stress")
   strain = ops.NDTest("GetResponse", 5, "strain")
   print("  Stress:", stress)
   print("  Strain:", strain)

Runtime Parameter Updates
-------------------------

.. code-block:: python

   # =============================================
   # Example 6: Runtime Parameter Updates
   # =============================================

   import openseespy.opensees as ops

   # Create material
   ops.nDMaterial("ElasticIsotropic", 6, 200000, 0.3)

   print("=== Runtime Parameter Update Test ===")

   # Initial test
   ops.NDTest("SetStrain", 6, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)
   initial_stress = ops.NDTest("GetStress", 6)[0]
   print(f"Initial stress: {initial_stress} MPa")

   # Update Young's modulus (assuming parameter ID 1 for E)
   # Note: Parameter IDs are material-specific - check material documentation
   new_E = 150000
   print(f"Updating Young's modulus to: {new_E} MPa")

   try:
       ops.NDTest("UpdateDoubleParameter", 6, 1, new_E)
       # Test with updated parameter
       ops.NDTest("SetStrain", 6, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)
       updated_stress = ops.NDTest("GetStress", 6)[0]
       print(f"Updated stress: {updated_stress} MPa")
       print(f"Expected stress: {new_E * 0.001} MPa")
   except Exception:
       print("Failed to update parameter (ID may be incorrect for this material)")

   # Update integer parameter example (if applicable)
   print("Attempting to update integer parameter...")
   try:
       ops.NDTest("UpdateIntegerParameter", 6, 1, 0)
       print("Integer parameter updated successfully")
   except Exception:
       print("Integer parameter update failed (not supported or incorrect ID)")

   ops.NDTest("CommitState", 6)

Automated Testing Procedure
---------------------------

.. code-block:: python

   # =============================================
   # Example 7: Automated Material Testing Procedure
   # =============================================

   import openseespy.opensees as ops

   def test_material(mat_tag, test_name, test_funcs):
       print(f"=== {test_name} ===")
       for func in test_funcs:
           print(f"Running {func.__name__}...")
           try:
               result = func(mat_tag)
           except Exception as err:
               print(f"  ERROR: {err}")
           else:
               if result == "OK":
                   print("  PASSED")
               else:
                   print(f"  FAILED: {result}")
       print("")

   def test_elastic_response(mat_tag):
       # Test linear elastic response
       test_strain = 0.001
       ops.NDTest("SetStrain", mat_tag, test_strain, 0.0, 0.0, 0.0, 0.0, 0.0)
       stresses = ops.NDTest("GetStress", mat_tag)
       stress11 = stresses[0]

       # Get tangent stiffness
       tangent = ops.NDTest("GetTangentStiffness", mat_tag)
       C11 = tangent[0]

       # Basic sanity checks
       if C11 <= 0:
           return f"Invalid tangent stiffness: {C11}"
       if abs(stress11) < 1e-10:
           return "No stress response to applied strain"
       return "OK"

   def test_symmetry(mat_tag):
       # Test material symmetry for elastic materials
       # Apply strain in direction 1, check response in direction 2
       ops.NDTest("SetStrain", mat_tag, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)
       stress22_1 = ops.NDTest("GetStress", mat_tag)[1]

       # Apply strain in direction 2, check response in direction 1
       ops.NDTest("SetStrain", mat_tag, 0.0, 0.001, 0.0, 0.0, 0.0, 0.0)
       stress11_2 = ops.NDTest("GetStress", mat_tag)[0]

       # For isotropic materials, these should be equal
       tolerance = 1e-6
       if abs(stress22_1 - stress11_2) > tolerance:
           return f"Material symmetry violated: {stress22_1} != {stress11_2}"
       return "OK"

   def test_energy_conservation(mat_tag):
       # Simple energy conservation test
       # Loading
       ops.NDTest("SetStrain", mat_tag, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)
       ops.NDTest("GetStress", mat_tag)

       # Unloading
       ops.NDTest("SetStrain", mat_tag, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0)
       stress11_unload = ops.NDTest("GetStress", mat_tag)[0]

       # For elastic materials, stress should return to zero
       if abs(stress11_unload) > 1e-10:
           return f"Elastic material not returning to zero stress: {stress11_unload}"
       return "OK"

   # Run automated tests
   ops.nDMaterial("ElasticIsotropic", 7, 200000, 0.3)
   test_funcs = [test_elastic_response, test_symmetry, test_energy_conservation]
   test_material(7, "Elastic Material Validation", test_funcs)

Integration with Analysis Workflow
----------------------------------

.. code-block:: python

   # =============================================
   # Example 8: Integration with Structural Analysis
   # =============================================

   # This example shows how to use NDTest for material calibration
   # before running a full structural analysis

   import openseespy.opensees as ops

   def calibrate_material(target_modulus, target_poisson):
       print("Material Calibration:")
       print(f"Target: E = {target_modulus}, ν = {target_poisson}")

       # Start with initial guess
       E_guess = target_modulus * 0.8
       nu_guess = target_poisson * 0.9

       for iteration in range(1, 11):
           print(f"Iteration {iteration}: E = {E_guess}, ν = {nu_guess}")

           # Create test material
           ops.nDMaterial("ElasticIsotropic", 99, E_guess, nu_guess)

           # Apply test strain
           ops.NDTest("SetStrain", 99, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)

           # Measure response
           measured_stress = ops.NDTest("GetStress", 99)[0]
           measured_modulus = measured_stress / 0.001

           # Measure Poisson effect
           lateral_strain = ops.NDTest("GetStrain", 99)[1]
           measured_poisson = -lateral_strain / 0.001

           print(f"  Measured: E = {measured_modulus}, ν = {measured_poisson}")

           # Update guesses (simple proportional correction)
           E_guess = E_guess * target_modulus / measured_modulus
           nu_guess = nu_guess * target_poisson / measured_poisson

           # Check convergence
           if (abs(measured_modulus - target_modulus) < 100 and
                   abs(measured_poisson - target_poisson) < 0.01):
               print("Calibration converged!")
               return E_guess, nu_guess

       print("Calibration did not fully converge")
       return E_guess, nu_guess

   # Run calibration
   final_E, final_nu = calibrate_material(30000, 0.2)

   print("Calibrated material properties:")
   print(f"E = {final_E} MPa")
   print(f"ν = {final_nu}")

   # Now use calibrated material in structural model
   ops.model("BasicBuilder", "-ndm", 3, "-ndf", 3)
   ops.nDMaterial("ElasticIsotropic", 1, final_E, final_nu)

   # ... continue with structural analysis ...
