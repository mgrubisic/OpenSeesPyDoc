.. include:: sub.txt

====================================================
Modified Elastic Beam Column Element (3D)
====================================================

This command is used to construct a ModElasticBeam3d element object (the three-dimensional counterpart of :doc:`ModElasticBeam2d`).
This element should be used for modeling of a structural element with an equivalent combination of one elastic element with stiffness-proportional damping, and two springs at its two ends with no stiffness proportional damping to represent a prismatic section.
The modeling technique is based on a number of analytical studies discussed in Zareian and Medina (2010) and Zareian and Krawinkler (2009) and is utilized in order to solve problems related to numerical damping in dynamic analysis of frame structures with concentrated plasticity springs.

.. function:: element('ModElasticBeam3d', eleTag, *eleNodes, A, E, G, J, Iy, Iz, K11y, K33y, K44y, K11z, K33z, K44z, transfTag, <'-mass', massDens>, <'-cMass'>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  a list of two element nodes
   ``A`` |float|                         cross-sectional area of element
   ``E`` |float|                         Young's Modulus
   ``G`` |float|                         Shear Modulus
   ``J`` |float|                         torsional moment of inertia of cross section
   ``Iy`` |float|                        second moment of area about the local y-axis
   ``Iz`` |float|                        second moment of area about the local z-axis
   ``K11y`` ``K33y`` ``K44y`` |float|    stiffness modifiers for bending about the local y-axis
   ``K11z`` ``K33z`` ``K44z`` |float|    stiffness modifiers for bending about the local z-axis
   ``transfTag`` |int|                   identifier for previously-defined coordinate-transformation (CrdTransf) object
   ``massDens`` |float|                  element mass per unit length (optional, default = 0.0)
   ``'-cMass'`` |str|                    to form consistent mass matrix (optional, default = lumped mass matrix)
   ===================================   ===========================================================================

.. note::

   In OpenSeesPy, **ModElasticBeam** may also be used as the element type: the 2D or 3D element is then chosen from the dimension of the model (``ndm``).

Element Formation
^^^^^^^^^^^^^^^^^

For structural elements with time invariant moment gradient, a prismatic beam element is to be replaced with a prismatic beam element composed of semi-rigid rotational springs at the ends and an elastic beam element in the middle.
The rotational stiffness at the ends of the original beam element is :math:`K_e=6EI/L` (where :math:`E` is the modulus of elasticity, :math:`I` the moment of inertia, and :math:`L` the length of the beam), and the ratio of the rotational spring stiffness, :math:`K_s`, to the elastic beam stiffness, :math:`K_e`, of the modified beam element is defined as :math:`n=K_s/K_e`.

**Elastic Element with 2-end Springs:**

* The elastic element in between the two springs should have an elastic moment of inertia equal to :math:`I_{mod}=(n+1)/n \cdot I`.
* The "n" times stiff rotational springs should have an elastic stiffness of :math:`K_s=6n \cdot EI_{mod}/L`.
* The elastic element should have an elastic stiffness coefficient :math:`K_{44}=6 \cdot (1+n)/(2+3n)`.
* The elastic element should have an elastic stiffness coefficient :math:`K_{11}=K_{33}=(1+2n)/(1+n) \cdot K_{44}`.
* The modified stiffness coefficient :math:`b_{mod}` for stiffness proportional damping of the elastic element is :math:`b_{mod}=1+(1/2n) \cdot b`.

**Elastic Element with 1-end Spring:**

* The elastic element in between the two springs should have an elastic moment of inertia equal to :math:`I_{mod}=(n+1)/n \cdot I`.
* The "n" times stiff rotational springs should have an elastic stiffness of :math:`K_s=6n \cdot EI_{mod}/L`.
* The elastic element should have an elastic stiffness coefficient :math:`K_{44}=6n/(1+3n)`.
* The elastic element should have an elastic stiffness coefficient :math:`K_{11}=(1+2 \cdot n)/(1+n) \cdot K_{44}`.
* The elastic element should have an elastic stiffness coefficient :math:`K_{33} = 2K_{44}`.
* The modified stiffness coefficient :math:`b_{mod}` for stiffness proportional damping of the elastic element is :math:`b_{mod}=1+(1/2n) \cdot b`.

For the 3D element the same relations apply independently to the bending about the local y-axis (``K11y``, ``K33y``, ``K44y``) and about the local z-axis (``K11z``, ``K33z``, ``K44z``).

Example
^^^^^^^

.. code-block:: python

   ops.geomTransf('Linear', 1, 0.0, 0.0, 1.0)
   ops.element('ModElasticBeam3d', 1, 1, 2, 0.04, 3.0e10, 1.25e10, 2.0e-4, 1.3e-4, 1.3e-4,
               1.0, 1.0, 1.0, 1.0, 1.0, 1.0, 1)

.. note::

   The values of the stiffness modifiers in the example above (all equal to 1.0) only illustrate the call syntax; compute them from the relations above for the chosen spring-to-beam stiffness ratio :math:`n`.

References
^^^^^^^^^^

#. Zareian, F. and Medina, R. A. (2010). "A practical method for proper modeling of structural damping in inelastic plane structural systems," Computers & Structures, Vol. 88, 1-2, pp. 45-53.
#. Zareian, F. and Krawinkler, H. (2009). "Simplified performance-based earthquake engineering" Technical Report 169, The John A. Blume Earthquake Engineering Research Center, Department of Civil Engineering, Stanford University, Stanford, CA.
#. `OpenSees Wiki page for ModElasticBeam <https://opensees.berkeley.edu/wiki/index.php/Elastic_Beam_Column_Element_with_Stiffness_Modifiers>`__

.. seealso::

   :doc:`ModElasticBeam2d`
