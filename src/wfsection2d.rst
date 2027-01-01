.. include:: sub.txt

=====================
 Wide Flange Section
=====================

.. function:: section('WFSection2d', secTag, matTag, d, tw, bf, tf, Nfw, Nff, <nfbf, nftw>, <'-GJ', GJ>, <'-nd', shape>, <'-warping'>)
   :noindex:

   This command allows the user to construct a WFSection2d object, which is an encapsulated fiber representation of a wide flange steel section appropriate for plane or 3D frame analysis.

   ================================   ===========================================================================
   ``secTag`` |int|                   unique section tag
   ``matTag`` |int|                   tag of uniaxialMaterial (or nDMaterial when ``'-nd'`` is given) assigned to each fiber
   ``d`` |float|                      section depth
   ``tw`` |float|                     web thickness
   ``bf`` |float|                     flange width
   ``tf`` |float|                     flange thickness
   ``Nfw`` |int|                      number of fibers along the depth of the web
   ``Nff`` |int|                      number of fibers through the thickness of each flange
   ``nfbf`` |int|                     number of fibers across the width of each flange (optional; default ``1``)
   ``nftw`` |int|                     number of fibers through the thickness of the web (optional; default ``1``)
   ``'-GJ', GJ`` |float|              torsional stiffness for 3D models with uniaxial materials (optional)
   ``'-nd', shape`` |float|           use an nDMaterial with shear shape factor ``shape`` to capture web shear response (optional)
   ``'-warping'`` |str|               include warping in 3D models when ``'-GJ'`` is specified (optional)
   ================================   ===========================================================================

.. note::

   #. ``WSection2d`` is an accepted alias for ``WFSection2d``.
   #. The section dimensions ``d``, ``tw``, ``bf``, and ``tf`` can be found in the AISC steel manual.
