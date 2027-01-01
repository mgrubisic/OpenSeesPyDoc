.. include:: sub.txt

=====================
 geomTransf commands
=====================

.. function:: geomTransf(transfType, transfTag, *transfArgs)

   The geometric-transformation command is used to construct a coordinate-transformation (CrdTransf) object, which transforms beam element stiffness and resisting force from the basic system to the global-coordinate system. The command has at least one argument, the transformation type.

   ================================   ===========================================================================
   ``transfType`` |str|               geomTransf type
   ``transfTag`` |int|                geomTransf tag.
   ``transfArgs`` |list|              a list of geomTransf arguments, must be preceded with ``*``.
   ================================   ===========================================================================

For example,

.. code-block:: python

   transfType = 'Linear'
   transfTag = 1
   transfArgs = []
   geomTransf(transfType, transfTag, *transfArgs)


The following contain information about available ``transfType``:


#. :doc:`LinearTransf`
#. :doc:`pdelta`
#. :doc:`corotational`
#. :doc:`CorotationalBattini`
#. :doc:`Corotational02`
#. :doc:`Spherical`


.. toctree::
   :maxdepth: 2
   :hidden:

   LinearTransf
   pdelta
   corotational
   CorotationalBattini
   Corotational02
   Spherical


.. figure:: /_static/geomTransf/ElementOrientation.png
   :align: center
   :width: 400px

   Element orientation (global Y vertical).


.. figure:: /_static/geomTransf/ElementVectors.png
   :align: center
   :width: 400px

   vecxz and the local x-z plane for the two elements. Element 1 (column along +Y) uses vecxz = (0, 0, -1); element 2 (beam along +X) uses vecxz = (0, 1, 0).


.. figure:: /_static/geomTransf/ElementCrossSection.png
   :align: center
   :width: 400px

   Element cross sections in their local y-z axes.


.. figure:: /_static/geomTransf/RigidElementOffsets.gif
   :align: center
   :width: 600px

   Rigid element offsets.
