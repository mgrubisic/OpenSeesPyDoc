.. include:: sub.txt

======================
Standard Brick Element
======================

This element is used to construct an eight-node brick element object, which uses a trilinear isoparametric formulation.


.. function:: element('stdBrick', eleTag,*eleNodes,matTag,<b1, b2, b3>,<'-damp', dampTag>,<'-lumped'>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  a list of eight element nodes in bottom and top faces and in counter-clockwise order
   ``matTag`` |int|                      tag of nDMaterial
   ``b1``  ``b2``  ``b3`` |float|        body forces in global x,y,z directions
   ``'-damp', dampTag`` |int|            tag of a previously defined elemental :doc:`damping` object (optional)
   ``'-lumped'`` |str|                   optional flag to form a lumped mass matrix instead of consistent mass (PR `#1683 <https://github.com/OpenSees/OpenSees/pull/1683>`__)
   ===================================   ===========================================================================

.. note::

   #. The valid queries to a Brick element when creating an ElementRecorder object are 'forces', 'stresses,' ('strains' version > 2.2.0) and 'material $matNum matArg1 matArg2 ...' Where $matNum refers to the material object at the integration point corresponding to the node numbers in the isoparametric domain.
   #. This element can only be defined in -ndm 3 -ndf 3


.. figure:: /_static/stdBrick/brick.png
    :align: center
    :figclass: align-center

    stdBrick Element Node Numbering

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/Standard_Brick_Element>`_
