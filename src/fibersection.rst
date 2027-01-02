.. include:: sub.txt

===============
 Fiber Section
===============

.. function:: section('Fiber', secTag, <'-GJ', GJ>, <'-noCentroid'>)
   :noindex:

   This command allows the user to construct a FiberSection object. Each FiberSection object is composed of Fibers, with each fiber containing a UniaxialMaterial, an area and a location (y,z). The dofs for 2D section are ``[P, Mz]``,
   for 3D are ``[P,Mz,My,T]``.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``'-GJ', GJ`` |float|              linear-elastic torsional stiffness assigned
                                      to the section (required in 3D unless ``'-torsion'`` is given)
   ``'-noCentroid'`` |str|            optional flag: do not shift fiber coordinates to the area-weighted centroid; compute section deformations about the ``(0, 0)`` origin instead
   ================================   ===========================================================================

.. function:: section('Fiber', secTag, '-torsion', torsionMatTag, <'-noCentroid'>)
   :noindex:

   This command allows the user to construct a FiberSection object. Each FiberSection object is composed of Fibers, with each fiber containing a UniaxialMaterial, an area and a location (y,z). The dofs for 2D section are ``[P, Mz]``,
   for 3D are ``[P,Mz,My,T]``.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``torsionMatTag`` |int|            uniaxialMaterial tag assigned to the section
                                      for torsional response (can be nonlinear)
   ``'-noCentroid'`` |str|            optional flag: do not shift fiber coordinates to the area-weighted centroid
   ================================   ===========================================================================

.. function:: section('FiberAsym', secTag, ys, zs, <'-GJ', GJ>, <'-torsion', torsionMatTag>)
   :noindex:

   Construct a 3D asymmetric fiber section (``FiberSectionAsym3d``, also registered under the Python alias ``'fiberSecAsym'`` in OpenSees-GRIT) for use with asymmetric beam-column elements (:doc:`dispBeamColumnAsym`, :doc:`mixedBeamColumnAsym`), specifying the shear-center coordinates ``(ys, zs)`` in the local section frame.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``ys, zs`` |float|                 shear-center coordinates in local section y and z axes
   ``'-GJ', GJ`` |float|              optional linear-elastic torsional stiffness
   ``'-torsion', torsionMatTag``      optional uniaxialMaterial tag for torsional response
   ================================   ===========================================================================

.. note::


   #. ``'Fiber'`` is also registered under the alias ``'fiberSec'``; ``'FiberAsym'`` is also registered under the alias ``'fiberSecAsym'`` (OpenSees-GRIT).
   #. The commands below should be called after the section command to generate all the fibers in the section.
   #. The patch and layer commands can be used to generate multiple fibers in a single command.


Commands to generate all fibers:

#. :doc:`fiber`
#. :doc:`patch`
#. :doc:`layer`
      
.. toctree::
   :maxdepth: 2
   :hidden:

   fiber
   patch
   layer
