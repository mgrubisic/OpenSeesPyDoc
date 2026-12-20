.. include:: sub.txt

==================
ShellANDeS Element
==================

This command constructs a three-node triangular linear-elastic shell element (ported from Xara / Felippa and Militello) formulated with the Assumed Natural DEviatoric Strain (ANDES) template for membrane-with-drilling and Kirchhoff plate bending behavior. Each node has 6 degrees of freedom including true corner drilling rotations without ad-hoc artificial penalty parameters.

Isotropic Form
--------------

.. function:: element('ShellANDeS', eleTag, n1, n2, n3, t, E, nu, rho)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``n1``, ``n2``, ``n3`` |int|          three corner node tags (counter-clockwise)
   ``t`` |float|                         shell thickness
   ``E`` |float|                         Young's modulus
   ``nu`` |float|                        Poisson's ratio
   ``rho`` |float|                       mass density per unit volume
   ===================================   ===========================================================================

Anisotropic Plane-Stress Form
-----------------------------

.. function:: element('ShellANDeS', eleTag, n1, n2, n3, t, E11, E22, E33, E12, E13, E23, v1, v2, v3, rho)
   :noindex:

   ==============================================================   ===================================================================
   ``E11``, ``E22``, ``E33``, ``E12``, ``E13``, ``E23`` |float|     components of the symmetric 3x3 plane-stress elasticity matrix
   ``v1``, ``v2``, ``v3`` |float|                                   material 1-axis orientation vector in global coordinates
   ``rho`` |float|                                                  mass density per unit volume
   ==============================================================   ===================================================================

.. note::

   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Passes both membrane and plate-bending patch tests accurately on unstructured triangular meshes.
   #. Implements full ``sendSelf`` / ``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses``.

References
----------

* C. A. Felippa and C. Militello, *Membrane Triangles with Corner Drilling Freedoms Part II: The ANDES Element*, Report CU-CDDC-91-24b, University of Colorado, Boulder, 1991.
* C. Militello and C. A. Felippa, *The First ANDES Elements: 9-DOF Plate Bending Triangles*, Report CU-CSSC-89-22, University of Colorado, Boulder, 1989.

.. seealso::

   :doc:`ASDShellT3`, :doc:`ShellDKGT`, :doc:`IGAShellMITC9`
