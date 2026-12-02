.. include:: sub.txt

============================================
 UVCmultiaxial and UVCplanestress Materials
============================================

.. function:: nDMaterial('UVCmultiaxial', matTag, E, nu, fy, QInf, b, DInf, a, N, C1, gamma1, ...)
              nDMaterial('UVCplanestress', matTag, E, nu, fy, QInf, b, DInf, a, N, C1, gamma1, ...)
   :noindex:

   ============================================   ====================================================
   ``matTag`` |int|                               unique nD material tag
   ``E`` |float|                                  elastic modulus
   ``nu`` |float|                                 Poisson ratio
   ``fy QInf b DInf a N C1 gamma1 ...`` |float|   as for the :doc:`UVCuniaxial <UVCuniaxial>` material
   ============================================   ====================================================

Discussion
^^^^^^^^^^

These commands are used to construct the multiaxial (three-dimensional) and plane stress versions of the Updated Voce-Chaboche (UVC) model [1]_, with the same hardening rules as the :doc:`UVCuniaxial <UVCuniaxial>` material. UVCmultiaxial is for solid elements, and UVCplanestress for plane stress elements and plate and shell sections. Calibrated parameters for structural steels are given on the UVCuniaxial page.

.. note::

   #. Set :math:`D_\infty = 0` to neglect the update of the model.

Example
^^^^^^^

The following example defines both materials for an A992 Gr. 50 flange, in MPa.

.. code-block:: python

   ops.nDMaterial('UVCmultiaxial', 1, 191020.0, 0.3, 373.72, 141.47, 15.20, 135.95, 211.16, 2, 25621.0, 235.12, 942.18, 3.16)
   ops.nDMaterial('UVCplanestress', 2, 191020.0, 0.3, 373.72, 141.47, 15.20, 135.95, 211.16, 2, 25621.0, 235.12, 942.18, 3.16)

.. [1] Hartloper, A.R., de Castro e Sousa, A. and Lignos, D.G. "Constitutive Modeling of Structural Steels: Nonlinear Isotropic/Kinematic Hardening Material Model and its Calibration", Journal of Structural Engineering, ASCE, doi:10.1061/(ASCE)ST.1943-541X.0002964.

Code Developed by: Alex Hartloper, EPFL
