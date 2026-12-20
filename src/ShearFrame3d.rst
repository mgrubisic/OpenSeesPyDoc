.. include:: sub.txt

=====================
ShearFrame3d Element
=====================

This command constructs a 3D shear-deformable (Timoshenko) displacement-based frame element (ported from Xara) supporting 2, 3, or 4 nodes with reduced Gauss-Legendre integration (:math:`n_{\text{en}} - 1` points) and pluggable Euclidean/corotational 3D frame transformations.

.. function:: element('ShearFrame3d', eleTag, n1, n2, <n3, <n4>>, transfTag, secTag)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``n1``, ``n2`` |int|                  end node tags (optional interior nodes ``n3`` for 3-node or ``n3, n4`` for 4-node interpolation)
   ``transfTag`` |int|                   tag of a previously defined 3D geometric transformation (``Linear``, ``PDelta``, ``Corotational``, or ``CorotationalBattini``)
   ``secTag`` |int|                      tag of a previously defined 3D section (:doc:`ElasticFrame`, :doc:`FrameFiber`, or classic OpenSees 3D section)
   ===================================   ===========================================================================

.. note::

   #. Also available under the alias ``ShearFrame``.
   #. Requires ``model('basic', '-ndm', 3, '-ndf', 6)``.
   #. Bridges standard OpenSees ``geomTransf`` tags automatically to Xara's ``FrameTransform`` / ``EuclidFrameTransf`` hierarchy (including ``BattiniIsometry`` when ``CorotationalBattini`` is selected).

.. seealso::

   :doc:`ExactFrame3d`, :doc:`PrismFrame3d`, :doc:`ForceFrame3d`, :doc:`MixedFrame3d`, :doc:`ElasticFrame`
