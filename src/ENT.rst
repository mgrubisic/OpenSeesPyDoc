.. include:: sub.txt

=============================
 Elastic-No Tension Material
=============================

.. function:: uniaxialMaterial('ENT', matTag, E, <A, B>)
   :noindex:

   This command is used to construct a uniaxial elastic-no tension material object.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``E`` |float|                         tangent stiffness in compression
   ``A`` |float|                         optional tension scaling factor (default ``0.0``)
   ``B`` |float|                         optional tension-shape parameter (default ``1.0``)
   ===================================   ===========================================================================

   In compression the stress is :math:`\sigma = E \varepsilon`; in tension it is :math:`\sigma = A E \tanh(B \varepsilon)` when :math:`A \neq 0`, and zero when :math:`A = 0` (the default).

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/Elastic-No_Tension_Material>`_
