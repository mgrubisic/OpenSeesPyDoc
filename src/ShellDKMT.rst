.. include:: sub.txt

=================
ShellDKMT Element
=================

.. _ShellDKMT:

This command constructs a three-node flat triangular shell element. The plate bending part is the Discrete Kirchhoff-Mindlin Triangle (DKMT) of Katili (1993), which includes transverse shear deformation; the membrane part is the constant strain triangle (CST) with a penalty-tied drilling DOF. Use with ``model('basic', '-ndm', 3, '-ndf', 6)``.

Unlike :doc:`ShellDKGT` (DKT, Kirchhoff only), the element is valid for both thin and moderately thick shells, and it reduces to DKT as the shear stiffness becomes large (no shear locking).

.. note::

   This element was added to the official OpenSees repository after v3.8.6 and is documented here for completeness with the official OpenSees documentation.

.. function:: element('ShellDKMT', eleTag, iNode, jNode, kNode, secTag, <'-drill', alpha>)
   :noindex:

   ========================================   ===========================================================================
   ``eleTag`` |int|                           unique element object tag
   ``iNode``, ``jNode``, ``kNode`` |int|      three nodes in clockwise or counter-clockwise order
   ``secTag`` |int|                           tag of a previously defined section object with 8 generalized strains
   ``alpha`` |float|                          penalty factor of the drilling DOF (optional; default ``1.0e-4``)
   ========================================   ===========================================================================

Tcl syntax:

.. code-block:: tcl

   element ShellDKMT $eleTag $iNode $jNode $kNode $secTag <-drill $alpha>

.. note::

   #. The section may be an :doc:`elasticMembranePlateSection`, a :doc:`plateFiberSection`, or a :doc:`LayeredShell` section. One section is used at each of the three mid-side integration points.
   #. The drilling DOF :math:`\theta_{z,i}` is tied to the in-plane rigid rotation of the CST, :math:`(v_{,x} - u_{,y})/2`, with the penalty stiffness :math:`k = \alpha \, D_{22} \, A / 3`, where :math:`D_{22}` is the membrane shear stiffness of the section and :math:`A` is the element area. Rigid body rotations are stress free.
   #. The shear energy is constant over the element (assumed shear strain field). The coupling matrices of the DKMT are formed with the initial section stiffness.
   #. This is a linear small-deformation formulation. ``-damp``, geometric nonlinearity, and a quadrilateral counterpart (DKMQ) are not implemented.
   #. The mass matrix is the consistent translational mass. Self weight can be applied with ``eleLoad('-ele', eleTag, '-type', '-selfWeight', xf, yf, zf)``.
   #. Valid :doc:`elementRecorder` queries include ``'forces'``, ``'globalForces'``, ``'stresses'``, ``'strains'``, and ``'material', matNum, ...`` (or ``'section', secNum, ...``).

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.section('ElasticMembranePlateSection', 1, 2.5e7, 0.2, 0.3, 2.4)
   ops.element('ShellDKMT', 1, 1, 2, 3, 1)
   ops.element('ShellDKMT', 2, 1, 3, 4, 1, '-drill', 1.0e-4)

References
----------

* I. Katili, "A new discrete Kirchhoff-Mindlin element based on Mindlin-Reissner plate theory and assumed shear strain fields - Part I: An extended DKT element for thick-plate bending analysis", *International Journal for Numerical Methods in Engineering*, 36 (1993) 1859-1883.

Code developed by: Nobuyuki Takimoto.

.. seealso::

   :doc:`ShellDKGT`, :doc:`ASDShellT3`, :doc:`ShellANDeS`
