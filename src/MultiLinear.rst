.. include:: sub.txt

===========
MultiLinear
===========

.. function:: uniaxialMaterial('MultiLinear', matTag, *pts)
   :noindex:

   This command is used to construct a uniaxial multilinear material object.

   ===================================   ===========================================================================
   ``matTag`` |int|                      integer tag identifying material
   ``pts`` |listf|                       a list of strain and stress points

                                         ``pts = [strain1, stress1, strain2, stress2, ..., ]``
   ===================================   ===========================================================================


The material follows a symmetric multi-linear envelope with inelastic hysteretic unloading and reloading.

.. figure:: /_static/MultiLinear/MultiLinear_Material2.png
   :align: center
   :figclass: align-center
   :name: fig-MultiLinear-hysteresis

   MultiLinear material hysteretic behavior.

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/MultiLinear_Material>`_
