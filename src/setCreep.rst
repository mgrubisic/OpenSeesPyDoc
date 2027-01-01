.. include:: sub.txt

================
setCreep command
================

.. function:: setCreep(flag)

   Enable or disable time-dependent creep and shrinkage evaluation in creep-capable concrete materials (such as :doc:`TDConcrete`, :doc:`TDConcreteEXP`, :doc:`TDConcreteMC10`, :doc:`TDConcreteMC10NL`, and :doc:`CreepShrinkageACI209`).

   ========================   =============================================================
   ``flag`` |int|             ``1`` to enable creep evaluation, ``0`` to disable it
   ========================   =============================================================

.. seealso::

   :doc:`TDConcrete`, :doc:`TDConcreteMC10`, :doc:`CreepShrinkageACI209`, :doc:`CreepMaterial`
