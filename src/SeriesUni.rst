.. include:: sub.txt

===================
 Series Material
===================

.. function:: uniaxialMaterial('Series', matTag, *matTags, <'-iter', maxIter, tol>)
   :noindex:

   This command is used to construct a series material object made up of an arbitrary number of previously-constructed UniaxialMaterial objects.

   ===========================================   ===========================================================================
   ``matTag`` |int|                              integer tag identifying material
   ``matTags`` |listi|                           identification tags of materials making up the material model
   ``'-iter', maxIter, tol`` |int|, |float|      optional maximum number of iterations and convergence tolerance for internal stress equilibrium across the series components (default ``maxIter=1``, ``tol=1e-10``)
   ===========================================   ===========================================================================

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/Series_Material>`_
