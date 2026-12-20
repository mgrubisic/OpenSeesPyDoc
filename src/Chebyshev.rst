.. include:: sub.txt

===========
 Chebyshev
===========

.. function:: beamIntegration('Chebyshev', tag, secTag, N)
              beamIntegration('Chebyshev', tag, N, *secTags)
   :noindex:

   Create a Gauss-Chebyshev ``beamIntegration`` object. Two forms are supported (prismatic and non-prismatic), as in :ref:`Lobatto-BeamIntegration`.

.. admonition:: Example

   .. code-block:: python

      import openseespy.opensees as ops

      ops.beamIntegration('Chebyshev', 1, 1, 5)
      ops.beamIntegration('Chebyshev', 2, 4, 1, 2, 2, 1)
