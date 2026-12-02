.. include:: sub.txt

===================================
 Elements for Sensitivity Analysis
===================================

.. function:: element('bbarBrickWithSensitivity', eleTag, node1, node2, node3, node4, node5, node6, node7, node8, matTag, <b1, b2, b3>, <'-lumped'>)
              element('quadWithSensitivity', eleTag, iNode, jNode, kNode, lNode, thick, type, matTag, <pressure, rho, b1, b2>)
              element('dispBeamColumnWithSensitivity', eleTag, iNode, jNode, transfTag, integrationTag, <'-mass', mass>)
   :noindex:

   These commands are used to construct versions of the standard brick, quad and displacement-based beam-column elements that support response sensitivity analysis by the Direct Differentiation Method (DDM): bbarBrickWithSensitivity, quadWithSensitivity and dispBeamColumnWithSensitivity. Their arguments are those of the :doc:`bbarBrick <bbarBrick>`, :doc:`quad <quad>` and :doc:`dispBeamColumn <dispBeamColumn>` elements.

   =================================   =====================================================================================
   ``eleTag`` |int|                    unique element object tag
   ``node1 ... node8`` 8 |integer|     nodes of the brick, numbered as in the figure below
   ``iNode jNode kNode lNode`` |int|   nodes of the quad, counter-clockwise
   ``matTag`` |int|                    tag of a previously defined nDMaterial
   ``b1 b2 b3`` |float|                body forces in the global directions (optional: default = 0.0)
   ``-lumped`` |str|                   use a lumped mass matrix (optional: default = consistent mass matrix)
   ``thick`` |float|                   thickness of the quad
   ``type`` |str|                      PlaneStrain or PlaneStress
   ``pressure`` |float|                surface pressure (optional: default = 0.0; must be zero for DDM sensitivity analysis)
   ``rho`` |float|                     mass density per unit volume (optional: default = 0.0)
   ``iNode jNode`` |int|               end nodes of the beam-column
   ``transfTag`` |int|                 tag of a previously defined :doc:`geomTransf`
   ``integrationTag`` |int|            tag of a previously defined :doc:`beamIntegration`
   ``mass`` |float|                    mass per unit length (optional: default = 0.0)
   =================================   =====================================================================================

.. figure:: /_static/SensitivityElements/bbarBrickNodes.png
   :align: center
   :width: 300px
   :figclass: align-center

   Node numbering of the brick element

Discussion
^^^^^^^^^^

The elements compute the derivatives of their responses with respect to the parameters of their materials and sections, as required by the DDM sensitivity analysis (see the **parameter** and **sensitivityAlgorithm** commands). The elements themselves have no sensitivity parameters: the parameters are those of the materials and sections they use, which must also support sensitivity.

.. note::

   #. The element recorder responses are those of the bbarBrick, quad and dispBeamColumn elements.

Code Developed by: Quan Gu, UC San Diego
