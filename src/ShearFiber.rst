.. include:: sub.txt

=========================================
MultiaxialFiber (ShearFiber) Section
=========================================

.. _ShearFiber:

.. note::

   **Xara feature.** ``MultiaxialFiber`` (also known as ``ShearFiber``) is available in `Xara <https://xara.dev/>`_ for modeling 3D frame cross-sections with coupled multiaxial shear deformation and warping modes. In OpenSees / OpenSees-GRIT, see :doc:`ndfiber` (``NDFiber``), :doc:`FrameFiber`, and :doc:`MCFTBeamFiber2d` for shear-coupled fiber sections.

A ``MultiaxialFiber`` section discretizes a frame cross-section into fibers with 3D or beam-fiber multiaxial material laws and optional warping modes.

Xara Python syntax:

.. code-block:: python

   import xara

   model = xara.Model(ndm=3, ndf=6)
   model.material("ElasticIsotropic", 1, E=200e9, nu=0.3)
   model.section("MultiaxialFiber", 1)
   model.fiber((y, z), A, material=1, section=1)  # optional warp=(...)

Tcl syntax (Xara):

.. code-block:: tcl

   section MultiaxialFiber $tag {
       fiber $y $z $area -material $matTag
   }

.. note::

   #. Each fiber accepts optional ``warp`` modes (up to three modes, each specified as ``[amplitude, d_dy, d_dz]``). When the host element does not carry independent warping DOFs, the element constrains the warping fields to match the section strain field.
   #. Valid :doc:`eleResponse` queries: ``'force'`` and ``'deformation'``.
   #. Valid :doc:`setParameter` target: ``'warp', fiber, field``.

.. seealso::

   :doc:`ndfiber`, :doc:`FrameFiber`, :doc:`fibersection`, :doc:`MCFTBeamFiber2d`
