.. include:: sub.txt

================
 NDTest Command
================

The NDTest command provides a comprehensive suite of testing functions for nDMaterial objects, allowing users to directly manipulate and query material states for testing, validation, and educational purposes. This functionality is particularly useful for material model development, verification, and understanding material behavior under controlled loading conditions.

.. warning::
   These commands are intended for material testing and debugging purposes. They should not be used in regular structural analysis models where materials should be tested through elements.

Command Syntax
--------------

The general syntax for NDTest commands is:

.. code-block:: python

   ops.NDTest(command, *arguments)

Where ``command`` specifies the specific operation to perform on the material, and ``arguments`` are the command-specific parameters.

Available Commands
------------------

The following commands are available within the NDTest framework:

SetStrain
^^^^^^^^^

Sets trial strain components on a specified nDMaterial.

.. code-block:: python

   ops.NDTest('SetStrain', matTag, eps11, eps22, eps33, gamma12, gamma23, gamma31)

===================   ============================================
``matTag`` |int|      Unique tag identifying the nDMaterial object
``eps11`` |float|     Normal strain in direction 1 (ε₁₁)
``eps22`` |float|     Normal strain in direction 2 (ε₂₂)
``eps33`` |float|     Normal strain in direction 3 (ε₃₃)
``gamma12`` |float|   Engineering shear strain γ₁₂
``gamma23`` |float|   Engineering shear strain γ₂₃
``gamma31`` |float|   Engineering shear strain γ₃₁
===================   ============================================

**Example:**

.. code-block:: python

   # Set a uniaxial strain state
   ops.NDTest("SetStrain", 1, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)

CommitState
^^^^^^^^^^^

Commits the current trial state of the material, making it the converged state.

.. code-block:: python

   ops.NDTest('CommitState', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

**Example:**

.. code-block:: python

   ops.NDTest("CommitState", 1)

PrintStrain
^^^^^^^^^^^

Prints the current strain state of the material to the OpenSees output stream.

.. code-block:: python

   ops.NDTest('PrintStrain', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

PrintStress
^^^^^^^^^^^

Prints the current stress state of the material to the OpenSees output stream.

.. code-block:: python

   ops.NDTest('PrintStress', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

GetStrain
^^^^^^^^^

Returns the current strain components as a list that can be assigned to a Python variable.

.. code-block:: python

   strainList = ops.NDTest('GetStrain', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

**Returns:** A list of 6 double values [ε₁₁, ε₂₂, ε₃₃, γ₁₂, γ₂₃, γ₃₁]

**Example:**

.. code-block:: python

   strains = ops.NDTest("GetStrain", 1)
   print("Strain components:", strains)

GetStress
^^^^^^^^^

Returns the current stress components as a list that can be assigned to a Python variable.

.. code-block:: python

   stressList = ops.NDTest('GetStress', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

**Returns:** A list of 6 double values [σ₁₁, σ₂₂, σ₃₃, τ₁₂, τ₂₃, τ₃₁]

**Example:**

.. code-block:: python

   stresses = ops.NDTest("GetStress", 1)
   print("Stress components:", stresses)

GetTangentStiffness
^^^^^^^^^^^^^^^^^^^

Returns the current tangent stiffness matrix as a flat list of 36 values.

.. code-block:: python

   stiffnessList = ops.NDTest('GetTangentStiffness', matTag)

================   ============================================
``matTag`` |int|   Unique tag identifying the nDMaterial object
================   ============================================

**Returns:** A list of 36 double values representing the 6×6 tangent stiffness matrix in row-major order:
[C₁₁, C₁₂, C₁₃, C₁₄, C₁₅, C₁₆, C₂₁, C₂₂, ..., C₆₆]

**Example:**

.. code-block:: python

   tangent = ops.NDTest("GetTangentStiffness", 1)
   # Access C11 component
   C11 = tangent[0]
   # Access C26 component  
   C26 = tangent[17]

GetResponse
^^^^^^^^^^^

Queries the material for custom responses specific to the material type.

.. code-block:: python

   responseList = ops.NDTest('GetResponse', matTag, responseType)

======================   ==============================================
``matTag`` |int|         Unique tag identifying the nDMaterial object
``responseType`` |str|   Type of response to query (material-dependent)
======================   ==============================================

**Returns:** A list of double values containing the requested response data.

**Common Response Types:** (varies by material type)
- "stress" - stress components
- "strain" - strain components  
- "tangent" - tangent stiffness
- "plasticStrain" - plastic strain components
- "backstress" - backstress tensor components
- Custom material-specific responses

**Example:**

.. code-block:: python

   # Get plastic strain from a plasticity model
   plastic_strain = ops.NDTest("GetResponse", 1, "plasticStrain")

   # Get damage variable from a damage model
   damage = ops.NDTest("GetResponse", 1, "damage")

UpdateIntegerParameter
^^^^^^^^^^^^^^^^^^^^^^

Updates an integer parameter in the material during runtime.

.. code-block:: python

   ops.NDTest('UpdateIntegerParameter', matTag, paramID, newValue)

==================   ================================================
``matTag`` |int|     Unique tag identifying the nDMaterial object
``paramID`` |int|    Integer parameter identifier (material-specific)
``newValue`` |int|   New integer value for the parameter
==================   ================================================

**Example:**

.. code-block:: python

   ops.NDTest("UpdateIntegerParameter", 1, 1, 0)

UpdateDoubleParameter
^^^^^^^^^^^^^^^^^^^^^

Updates a double-precision parameter in the material during runtime.

.. code-block:: python

   ops.NDTest('UpdateDoubleParameter', matTag, paramID, newValue)

====================   ================================================
``matTag`` |int|       Unique tag identifying the nDMaterial object
``paramID`` |int|      Integer parameter identifier (material-specific)
``newValue`` |float|   New double value for the parameter
====================   ================================================

**Example:**

.. code-block:: python

   ops.NDTest("UpdateDoubleParameter", 1, 1, 2.1e-5)

Usage Examples
--------------

Complete Material Test Procedure
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Here's a complete example of how to use NDTest commands to test a material:

.. code-block:: python

   import openseespy.opensees as ops

   # Create a simple elastic material
   ops.nDMaterial("ElasticIsotropic", 1, 200000, 0.3)

   # Test procedure 1: Uniaxial tension
   print("=== Uniaxial Tension Test ===")

   # Apply strain increment
   ops.NDTest("SetStrain", 1, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)

   # Get and display results
   strains = ops.NDTest("GetStrain", 1)
   stresses = ops.NDTest("GetStress", 1)
   print("Strain:", strains)
   print("Stress:", stresses)

   # Commit the state
   ops.NDTest("CommitState", 1)

   # Test procedure 2: Shear test  
   print("=== Pure Shear Test ===")
   ops.NDTest("SetStrain", 1, 0.0, 0.0, 0.0, 0.002, 0.0, 0.0)
   stresses = ops.NDTest("GetStress", 1)
   print("Shear stress:", stresses)
   ops.NDTest("CommitState", 1)

   # Test procedure 3: Get tangent stiffness
   print("=== Tangent Stiffness ===")
   tangent = ops.NDTest("GetTangentStiffness", 1)
   print("C11 =", tangent[0])
   print("C12 =", tangent[1])

Cyclic Loading Test
^^^^^^^^^^^^^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # Create a material with cyclic behavior
   ops.nDMaterial("J2Plasticity", 1, 27, 0.3, 0.001, 300, 20.0, 0.0)

   # Cyclic loading parameters
   cycles = 5
   max_strain = 0.01
   strain_increment = 0.001

   # Apply cyclic loading
   for cycle in range(cycles):
       print(f"Cycle {cycle}")

       # Loading
       num_steps = int(max_strain / strain_increment)
       for i in range(num_steps + 1):
           strain = i * strain_increment
           ops.NDTest("SetStrain", 1, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
           stress = ops.NDTest("GetStress", 1)[0]
           print(f"{strain} {stress}")
           ops.NDTest("CommitState", 1)

       # Unloading
       for i in range(num_steps, -1, -1):
           strain = i * strain_increment
           ops.NDTest("SetStrain", 1, strain, 0.0, 0.0, 0.0, 0.0, 0.0)
           stress = ops.NDTest("GetStress", 1)[0]
           print(f"{strain} {stress}")
           ops.NDTest("CommitState", 1)

Parameter Study
^^^^^^^^^^^^^^^

.. code-block:: python

   import openseespy.opensees as ops

   # Create material
   ops.nDMaterial("ElasticIsotropic", 1, 200000, 0.3)

   # Study effect of Poisson's ratio
   poissons = [0.15, 0.20, 0.25, 0.30, 0.35, 0.40]

   for nu in poissons:
       # Update Poisson's ratio
       ops.NDTest("UpdateDoubleParameter", 1, 2, nu)

       # Apply uniaxial strain
       ops.NDTest("SetStrain", 1, 0.001, 0.0, 0.0, 0.0, 0.0, 0.0)

       # Get lateral strain (should be -nu*axial_strain for elastic material)
       strains = ops.NDTest("GetStrain", 1)
       lateral_strain = strains[1]

       print(f"Poisson's ratio: {nu}, Lateral strain: {lateral_strain}")

       ops.NDTest("CommitState", 1)

Implementation Details
----------------------

The NDTest command framework is implemented in ``OpenSeesNDTestCommands.cpp`` and consists of:

Core Components
^^^^^^^^^^^^^^^

1. **Command Registration System**: Uses a function map to associate command strings with their corresponding handler functions
2. **Material Interface**: Interfaces directly with the NDMaterial class hierarchy
3. **Error Handling**: Comprehensive error checking and reporting through the OpenSees opserr stream
4. **Data Conversion**: Handles conversion between OpenSees internal data structures and Python lists

Technical Specifications
^^^^^^^^^^^^^^^^^^^^^^^^

**Strain/Stress Ordering**: All 6-component vectors follow the engineering convention:
- Normal components: (ε₁₁, ε₂₂, ε₃₃) or (σ₁₁, σ₂₂, σ₃₃)
- Shear components: (γ₁₂, γ₂₃, γ₃₁) or (τ₁₂, τ₂₃, τ₃₁)

**Tangent Stiffness Matrix**: Returned as a flat array in row-major order for the 6×6 matrix C where:
dσ = C : dε (using tensor notation)

**Parameter Updates**: Parameter IDs are material-specific and typically defined in the material's documentation or source code.

Error Handling
--------------

The NDTest commands include comprehensive error checking:

- **Material Existence**: Verifies the material tag exists before operations
- **Input Validation**: Checks for correct number and type of arguments
- **Parameter Validation**: Validates parameter ranges where applicable
- **Memory Management**: Ensures proper handling of temporary data structures

Common error messages and their meanings:

.. code-block:: text

   WARNING too few arguments: NDTest cmd?
   # Command requires additional arguments

   WARNING NDTest type UnknownCommand is unknown  
   # Command not recognized

   material with tag X does not exist
   # Material tag not found in model

   need 6 components of floating-point strains
   # SetStrain requires exactly 6 strain components

Best Practices
--------------

When using NDTest commands, consider these best practices:

1. **Material Testing**: Use for isolated material testing, not in structural analyses
2. **State Management**: Always commit states when appropriate to maintain material history
3. **Error Checking**: Wrap commands in ``try``/``except`` blocks when possible
4. **Documentation**: Document parameter IDs and response types for custom materials
5. **Performance**: Consider performance implications when using in loops

Integration with Analysis
-------------------------

While NDTest commands are primarily for material testing, they can be integrated with analysis workflows:

- **Pre-analysis Calibration**: Calibrate material parameters before main analysis
- **Post-analysis Verification**: Verify material states after analysis completion
- **Batch Testing**: Automate material testing procedures
- **Educational Use**: Demonstrate material behavior concepts

For detailed examples and advanced usage patterns, see :doc:`NDTest_examples`.

See Also
--------

- :doc:`ndMaterial` - Main nDMaterial command documentation
- :doc:`testUniaxialMaterial` - Basic material testing commands
- :doc:`NDTest_examples` - Comprehensive usage examples
- Material-specific documentation for available response types and parameter IDs
- OpenSees examples repository for complete testing procedures
