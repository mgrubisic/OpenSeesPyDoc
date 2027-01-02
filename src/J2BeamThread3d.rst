.. include:: sub.txt

==========================
 J2BeamThread3d nDMaterial
==========================

.. _J2BeamThread3d:

.. important::

   **OpenSees-GRIT extension (after v3.8.7.1).** ``J2BeamThread3d`` (ported from Xara) is available on the OpenSees-GRIT development ``master`` branch in both the Python and Tcl interpreters; it is not yet included in released public wheels.

This command constructs a thread-safe 3D :math:`J_2` plasticity multiaxial material constrained to the three-component beam-fiber stress state (:math:`\sigma_{22} = \sigma_{33} = \sigma_{23} = 0`), with isotropic and linear kinematic hardening and a consistent algorithmic tangent.

.. function:: nDMaterial('J2BeamThread3d', matTag, E, nu, sigmaY, Hiso, Hkin, <rho>)
   :noindex:

   =====================   ==========================================================================
   ``matTag`` |int|        unique nDMaterial tag
   ``E`` |float|           elastic Young's modulus
   ``nu`` |float|          Poisson's ratio
   ``sigmaY`` |float|      initial uniaxial yield stress :math:`\sigma_y`
   ``Hiso`` |float|        linear isotropic hardening modulus :math:`H_{\text{iso}}`
   ``Hkin`` |float|        linear kinematic hardening modulus :math:`H_{\text{kin}}`
   ``rho`` |float|         mass density (optional, default ``0.0``)
   =====================   ==========================================================================

Formulation and Usage
---------------------

``J2BeamThread3d`` integrates the von Mises (:math:`J_2`) flow rule directly in the reduced three-component beam-fiber stress space :math:`(\sigma_{11}, \tau_{12}, \tau_{13})` with the exact plane-beam constraint :math:`\sigma_{22} = \sigma_{33} = \sigma_{23} = 0`, avoiding the nested static-condensation wrapper required by :doc:`BeamFiber`. It is designed as the native multiaxial fiber constitutive law for :doc:`ShearFiber` (``MultiaxialFiber``) and :doc:`ndfiber` (``NDFiber``) 3D sections.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)

   E, nu, fy = 200.0e9, 0.3, 250.0e6
   ops.nDMaterial('J2BeamThread3d', 1, E, nu, fy, 1.0e9, 1.0e9)

   ops.section('MultiaxialFiber', 1)
   ops.fiber( 0.05,  0.05, 0.0025, 1)
   ops.fiber(-0.05,  0.05, 0.0025, 1)
   ops.fiber(-0.05, -0.05, 0.0025, 1)
   ops.fiber( 0.05, -0.05, 0.0025, 1)

.. note::

   #. Also registered under the alias ``'J2BeamThread'`` in both Python and Tcl.
   #. Supports ``sendSelf``/``recvSelf`` serialization and is registered in ``FEM_ObjectBrokerAllClasses`` (``ND_TAG_J2BeamThread3d``) for parallel MPI execution and :doc:`save` / :doc:`restore`.

References
----------

* Scott, M. H. "Direct Differentiation of the J2 Plasticity Model under Assumed Stress States."
* Perez, C. M., and Filippou, F. C. (Xara / OpenSees).

.. seealso::

   :doc:`ShearFiber`, :doc:`J2BeamFiber`, :doc:`J2Plasticity`, :doc:`BeamFiber`, :doc:`ndfiber`
