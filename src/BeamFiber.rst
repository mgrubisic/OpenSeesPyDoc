.. include:: sub.txt

====================
 BeamFiber Material
====================

.. function:: nDMaterial('BeamFiber', matTag, threeDTag)
   :noindex:

   ===================   =========================================================
   ``matTag`` |int|      unique nD material tag
   ``threeDTag`` |int|   tag of a previously defined three-dimensional nD material
   ===================   =========================================================

Discussion
^^^^^^^^^^

This command is used to construct a BeamFiber material, a wrapper that converts a three-dimensional nD material into a beam fiber material, by static condensation: the stress components that must be zero in the beam fiber (:math:`\sigma_{22} = \sigma_{33} = \sigma_{23} = 0`) state are condensed out by iterating on the corresponding strain components. Any three-dimensional nD material can be used.

.. note::

   #. Use it with the NDFiber section of beam-column elements.
   #. **BeamFiber2d** (also BeamFiberMaterial2d) gives the 2D beam fiber state, with :math:`\sigma_{11}` and :math:`\sigma_{12}`, and **BeamFiber2dPS** a 2D state based on plane stress.

Example
^^^^^^^

The following example converts the elastic isotropic material **1** into a beam fiber material.

.. code-block:: python

   ops.nDMaterial('ElasticIsotropic', 1, 29000.0, 0.3)
   ops.nDMaterial('BeamFiber', 2, 1)

Code Developed by: **Michael H. Scott**
