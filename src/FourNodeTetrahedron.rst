.. include:: sub.txt

===================
FourNodeTetrahedron
===================

This command is used to construct a standard four-node tetrahedron element objec with one-point Gauss integration.


.. function:: element('FourNodeTetrahedron', eleTag,*eleNodes,matTag, <b1,b2,b3>, <'-doInitDisp', value>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  a list of four element nodes
   ``matTag`` |int|                      tag of nDMaterial
   ``b1``  ``b2``  ``b3`` |float|        body forces in global x,y,z directions
   ``'-doInitDisp', value`` |int|        optional flag (``1`` to consider initial nodal displacements when adding the element during staged construction; default ``0``; PR `#1372 <https://github.com/OpenSees/OpenSees/pull/1372>`__)
   ===================================   ===========================================================================


.. figure:: /_static/FourNodeTetrahedron/FourNodeTetrahedron.png
    :align: center
    :figclass: align-center

    FourNodeTetrahedron Element Node Numbering

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/FourNodeTetrahedron>`_
