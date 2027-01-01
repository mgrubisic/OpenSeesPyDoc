.. include:: sub.txt

==========================
twoNodeLinkSection Element
==========================

.. _twoNodeLinkSection:

This command constructs a two-node link element whose force-deformation behavior is governed by a coupled **section** constitutive law (a single :doc:`section` object, such as an :doc:`elasticSection`, :doc:`fibersection`, or :doc:`ASDCoupledHinge3D`) instead of independent uniaxial materials per DOF. It works in 1D, 2D, and 3D and supports optional :math:`P\text{--}\Delta` moments, shear distance ratios, Rayleigh damping, and lumped mass.

.. note::

   In `Xara <https://xara.dev/>`_, this element is also documented under the name ``FrameLink`` (``model.element("FrameLink", tag, nodes, section, ...)``). Support for ``twoNodeLinkSection`` in :doc:`MPCORecorder` was added in OpenSees PR `#1721 <https://github.com/OpenSees/OpenSees/pull/1721>`__.

.. function:: element('twoNodeLinkSection', eleTag, iNode, jNode, secTag, <'-orient', *vecx, *vecyp>, <'-pDelta', *Mratio>, <'-shearDist', *sDratios>, <'-doRayleigh'>, <'-mass', mass>)
   :noindex:

   ========================================   ===========================================================================
   ``eleTag`` |int|                           unique element object tag
   ``iNode``, ``jNode`` |int|                 end node tags
   ``secTag`` |int|                           tag of a previously defined :doc:`section` object
   ``'-orient', *vecx, *vecyp`` |listf|       optional local orientation vectors: ``vecx = [x1, x2, x3]`` (local x-axis) and ``vecyp = [yp1, yp2, yp3]`` (vector in local x-y plane). If only 3 values are given, they define ``vecx`` in 1D/2D or ``vecyp`` in 3D (with ``vecx`` along the element chord).
   ``'-pDelta', *Mratio`` |listf|             optional :math:`P\text{--}\Delta` moment distribution ratios: ``[rMz1, rMz2]`` in 2D or ``[rMy1, rMy2, rMz1, rMz2]`` in 3D (each :math:`\ge 0`, with :math:`r_{M,1} + r_{M,2} \le 1.0`)
   ``'-shearDist', *sDratios`` |listf|        optional shear distance ratios measured from node *i* as fractions of element length: ``[sDy]`` in 2D or ``[sDy, sDz]`` in 3D (default ``0.5``)
   ``'-doRayleigh'`` |str|                    optional flag to include Rayleigh damping from the element
   ``'-mass', mass`` |float|                  optional element mass (split equally between the two nodes; default ``0.0``)
   ========================================   ===========================================================================

.. note::

   #. Unlike :doc:`twoNodeLink`, which assigns independent uniaxial springs to selected local directions, ``twoNodeLinkSection`` uses a single ``SectionForceDeformation`` object so axial-flexural-shear-torsional interaction is handled directly at the section level.
   #. Valid :doc:`elementRecorder` / :doc:`eleResponse` queries include ``'force'`` / ``'globalForce'``, ``'localForce'``, ``'basicForce'``, ``'basicDeformation'``, ``'basicStiffness'``, and ``'section', ...``.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 6)
   ops.node(1, 0.0, 0.0, 0.0)
   ops.node(2, 0.0, 0.0, 1.0)
   ops.section('Elastic', 1, 2.0e8, 0.01, 1.0e-4, 1.0e-4, 8.0e7, 2.0e-4)
   ops.element('twoNodeLinkSection', 1, 1, 2, 1, '-orient', 0.0, 0.0, 1.0, 1.0, 0.0, 0.0)

.. seealso::

   :doc:`twoNodeLink`, :doc:`zeroLengthSection`, :doc:`ASDCoupledHinge3D`
