.. include:: sub.txt

================
AxialSp Material
================

.. function:: uniaxialMaterial('AxialSp', matTag,sce, fty, fcy, <bte, bty, bcy, fcr>)
   :noindex:

   This command is used to construct a uniaxial AxialSp material object. This material model produces axial stress-strain curve of elastomeric bearings.


   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``sce`` |float|                       compressive modulus
   ``fty``    ``fcy`` |float|            yield stress under tension (   ``fty``) and compression (   ``fcy``) (see note 1)
   ``bte``  ``bty``  ``bcy`` |float|     reduction rate for tensile elastic range (   ``bte``), tensile yielding (   ``bty``) and compressive yielding (   ``bcy``) (see note 1)
   ``fcr`` |float|                       target point stress (see note 1)
   ===================================   ===========================================================================

.. note::

   #. Input parameters are required to satisfy followings.

      ``fcy`` < 0.0 <    ``fty``

      0.0 <=    ``bty`` <    ``bte`` <= 1.0

      0.0 <=    ``bcy`` <= 1.0

      ``fcy`` <=    ``fcr`` <= 0.0


This command is used to construct an AxialSp material, which produces the axial stress-strain curve of elastomeric bearings.

.. figure:: /_static/AxialSp/AxialSp_note1.png
   :align: center
   :width: 40%

   Parameters of the AxialSp material

.. figure:: /_static/AxialSp/AxialSp_note2.png
   :align: center
   :width: 40%

   Target point stress $fcr

.. figure:: /_static/AxialSp/AxialSp_StressStrain.png
   :align: center
   :width: 45%

   Stress-strain response of the AxialSp material


.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/AxialSp_Material>`_
