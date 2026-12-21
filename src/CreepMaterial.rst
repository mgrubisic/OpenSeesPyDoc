.. include:: sub.txt

=======================
CreepMaterial (Creep)
=======================

This command constructs a time-dependent creep and shrinkage uniaxial material wrapper (ported from Xara, developed by Michael H. Scott based on the ``TDConcrete`` formulation by Knaack, Tosic, and Kurama). It can either wrap any existing ``uniaxialMaterial`` (10-argument form) or construct an internal ``Concrete02IS`` concrete law with creep and shrinkage (15-argument form).

.. function:: uniaxialMaterial('Creep', matTag, wrapTag, age, epsshu, epssha, tcr, epscru, epscra, epscrd, tcast)
   :noindex:

.. function:: uniaxialMaterial('Creep', matTag, fc, fcu, epscu, ft, Ec, beta, age, epsshu, epssha, tcr, epscru, epscra, epscrd, tcast)
   :noindex:

   =============================   ===========================================================================
   ``matTag`` |int|                unique uniaxial material tag
   ``wrapTag`` |int|               tag of the wrapped ``uniaxialMaterial`` (10-argument wrapper form)
   ``fc`` |float|                  compressive strength (negative, 15-argument form)
   ``fcu`` |float|                 crushing strength (negative, 15-argument form)
   ``epscu`` |float|               ultimate crushing strain (negative, 15-argument form)
   ``ft`` |float|                  tensile strength (positive, 15-argument form)
   ``Ec`` |float|                  initial elastic modulus (15-argument form)
   ``beta`` |float|                tension softening parameter (15-argument form)
   ``age`` |float|                 concrete age at first loading (days)
   ``epsshu`` |float|              ultimate shrinkage strain (negative for contraction)
   ``epssha`` |float|              shrinkage time-development parameter (days)
   ``tcr`` |float|                 reference creep loading age (days)
   ``epscru`` |float|              ultimate creep coefficient :math:`\phi_u`
   ``epscra`` |float|              creep exponent parameter
   ``epscrd`` |float|              creep time-development parameter (days)
   ``tcast`` |float|               casting time offset (days)
   =============================   ===========================================================================

.. note::

   #. Also available under the alias ``CreepMaterial``.
   #. Time evolution is driven by the active OpenSees domain pseudo-time (use ``setTime`` and ``LoadControl`` steps under sustained loads).
   #. Supports recorders ``'creep'``, ``'mech'``, ``'shrink'``, ``'total'``, ``'stress'``, and ``'strain'``.
   #. Supports full ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``MAT_TAG_CreepMaterial``).

.. seealso::

   :doc:`TDConcrete`, :doc:`CreepShrinkageACI209`, :doc:`Concrete02IS`
