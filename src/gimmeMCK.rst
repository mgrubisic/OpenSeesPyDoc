.. include:: sub.txt

=====================
 GimmeMCK Integrator
=====================

.. function:: integrator('GimmeMCK', m, c, k, ki)
   :noindex:

   ==============   ================================================================
   ``m`` |float|    factor on the mass matrix
   ``c`` |float|    factor on the damping matrix
   ``k`` |float|    factor on the current tangent stiffness matrix
   ``ki`` |float|   factor on the initial stiffness matrix (optional: default = 0.0)
   ==============   ================================================================

Discussion
^^^^^^^^^^

This command is used to construct a GimmeMCK integrator. It forms the matrix

.. math::

   \mathbf{A} = m \mathbf{M} + c \mathbf{C} + k \mathbf{K}_T + k_i \mathbf{K}_I

so that the mass, damping or stiffness matrix of the model can be obtained, by setting one factor to 1.0 and the others to 0.0, performing one analysis step, and printing the matrix with the :doc:`printA` command [MHS2020]_.

.. note::

   #. Use a **FullGeneral** system (see :doc:`system`), as :doc:`printA` needs the full matrix.
   #. **ZZTop** is another name for this integrator.

Example
^^^^^^^

The following example obtains the stiffness, mass and damping matrices of a model.

.. code-block:: python

   import numpy as np

   ops.system('FullGeneral')
   ops.analysis('Transient')

   # Mass
   ops.integrator('GimmeMCK',1.0,0.0,0.0)
   ops.analyze(1,0.0)

   # Number of equations in the model
   N = ops.systemSize() # Has to be done after analyze

   M = ops.printA('-ret') # Or use ops.printA('-file','M.out')
   M = np.array(M) # Convert the list to an array
   M.shape = (N,N) # Make the array an NxN matrix

   # Stiffness
   ops.integrator('GimmeMCK',0.0,0.0,1.0)
   ops.analyze(1,0.0)
   K = ops.printA('-ret')
   K = np.array(K)
   K.shape = (N,N)

   # Damping
   ops.integrator('GimmeMCK',0.0,1.0,0.0)
   ops.analyze(1,0.0)
   C = ops.printA('-ret')
   C = np.array(C)
   C.shape = (N,N)

.. [MHS2020] Scott, M. H., Gimme All Your Damping, All Your Mass and Stiffness Too (https://portwooddigital.com/2020/05/17/gimme-all-your-damping-all-your-mass-and-stiffness-too/)

Code Developed by: |MHS|
