.. include:: sub.txt

=================
 Elastic Section
=================

.. function:: section('Elastic', secTag, E_mod, A, Iz, G_mod=None, alphaY=None)
   :noindex:

.. function:: section('Elastic', secTag, E_mod, A, Iz, Iy, G_mod, Jxx, alphaY=None, alphaZ=None, <'-Izy', Izy>)
   :noindex:

   This command allows the user to construct an ElasticSection. The inclusion of shear deformations is optional. The dofs for 2D elastic section are ``[P, Mz]``,
   for 3D are ``[P,Mz,My,T]``.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``E_mod`` |float|                  Young's Modulus
   ``A`` |float|                      cross-sectional area of section
   ``Iz`` |float|                     second moment of area about the local z-axis
   ``Iy`` |float|                     second moment of area about the local y-axis
                                      (required for 3D analysis)
   ``G_mod`` |float|                  Shear Modulus (optional for 2D analysis,
                                      required for 3D analysis)
   ``Jxx`` |float|                    torsional moment of inertia of section
                                      (required for 3D analysis)
   ``alphaY`` |float|                 shear shape factor along the local y-axis (optional)
   ``alphaZ`` |float|                 shear shape factor along the local z-axis (optional)
   ``Izy`` |float|                    product of inertia about the local axes (3D only, optional, default ``0``)
   ================================   ===========================================================================


.. note::

   #. The elastic section can be used in the nonlinear beam column elements, which is useful in the initial stages of developing a complex model.
   #. Shear deformations are included only if all shear arguments are given: ``G_mod`` and ``alphaY`` in 2D, ``alphaY`` and ``alphaZ`` in 3D.
   #. ``'-Izy'`` couples bending about the two local axes, :math:`M_z = E(I_z\kappa_z + I_{zy}\kappa_y)` and :math:`M_y = E(I_y\kappa_y + I_{zy}\kappa_z)`, for sections whose local axes are not principal axes. Give it after ``alphaY`` and ``alphaZ``; the command fails if it stands before them. The value is not checked: :math:`I_{zy}^2 < I_z I_y` is required. The option was added to the official OpenSees in December 2026 (`#1897 <https://github.com/OpenSees/OpenSees/pull/1897>`__) and is not in the ``openseespy-grit`` wheels up to version 3.8.7.1.
