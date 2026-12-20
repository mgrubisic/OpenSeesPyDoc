.. include:: sub.txt

===============
Brick02 Element
===============

This command constructs an eight-node isoparametric 3D brick element (ported from Xara) using stack-allocated ``MatrixND`` / ``VectorND`` storage for improved cache locality and lower heap overhead compared to :doc:`stdBrick`, while supporting identical node numbering, body forces, and 3D ``nDMaterial`` constitutive models.

.. function:: element('Brick02', eleTag, *eleNodes, matTag, <b1, b2, b3>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  list of eight element node tags (bottom face 1-4, top face 5-8, counter-clockwise)
   ``matTag`` |int|                      tag of a previously defined 3D ``nDMaterial``
   ``b1``, ``b2``, ``b3`` |float|        optional constant body forces in global x, y, z directions (default ``0.0``)
   ===================================   ===========================================================================

.. note::

   #. Requires ``model('basic', '-ndm', 3, '-ndf', 3)``.
   #. Uses full :math:`2 \times 2 \times 2` Gauss-Legendre integration.
   #. Valid element recorder / ``eleResponse`` queries include ``'forces'``, ``'stresses'``, ``'strains'``, ``'stressAtNodes'`` (extrapolated Gauss-point stresses at the 8 nodes), and ``'material', ip, ...``.
   #. Implements ``sendSelf`` / ``recvSelf`` and is registered in ``FEM_ObjectBrokerAllClasses`` for ``OpenSeesMP`` and database ``save``/``restore``.

Example
-------

.. code-block:: python

   import openseespy.opensees as ops

   ops.wipe()
   ops.model('basic', '-ndm', 3, '-ndf', 3)
   ops.nDMaterial('ElasticIsotropic', 1, 25000.0, 0.2, 2.4)
   # Define 8 nodes of a unit cube ...
   ops.element('Brick02', 1, 1, 2, 3, 4, 5, 6, 7, 8, 1)

.. seealso::

   :doc:`stdBrick`, :doc:`TotalLagrangianFD8NodeBrick`, :doc:`TotalLagrangianFD20NodeBrick`
