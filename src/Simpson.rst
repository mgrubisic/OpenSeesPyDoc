.. include:: sub.txt

=========
 Simpson
=========

.. function:: beamIntegration('Simpson', tag, secTag, N)
              beamIntegration('Simpson', tag, N, *secTags)
   :noindex:

   Create a Simpson ``beamIntegration`` object (``SimpsonBeamIntegration``). Two forms are supported (prismatic and non-prismatic), as in :ref:`Lobatto-BeamIntegration`.

.. admonition:: Example

   .. code-block:: python

      import openseespy.opensees as ops

      ops.beamIntegration('Simpson', 1, 1, 5)
      ops.beamIntegration('Simpson', 2, 5, 1, 2, 2, 2, 1)
