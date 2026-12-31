.. include:: sub.txt

.. _modalResponse:

=====================
modalResponse command
=====================

.. function:: modalResponse(mode, <'-eps', eps>, '-ele', eleTag, *args)

   Returns the response of an element (section forces, nodal forces, stresses, ...) to a mode shape, with the eigenvector normalized as in the last call to :doc:`modalProperties`. The committed state of the element is restored, so the response to static loads is kept.

   ========================   ===========================================================================
   ``mode`` |int|             1-based index of the mode
   ``eps`` |float|            factor of the mode shape while the response is computed, ``eps > 0``; the
                              response is divided by it (optional, default ``1.0``)
   ``eleTag`` |int|           element tag
   ``args`` |list|            the arguments of :doc:`eleResponse` after the element tag
   ========================   ===========================================================================

.. important::

   The command was added to the official OpenSees in December 2026 (`#1922 <https://github.com/OpenSees/OpenSees/pull/1922>`__). It is **not** in the ``openseespy-grit`` wheels up to version 3.8.7.1. See also the `official page <https://opensees.github.io/OpenSeesDocumentation/user/manual/analysis/modalResponse.html>`__ of its author, on which the limits below are based.

:doc:`responseSpectrumAnalysis` gives the response already multiplied by the participation factor and the spectral ordinate, and it overwrites the state of the model with the modal displacements. ``modalResponse`` gives the response to the mode shape alone, :math:`r_i`. The peak response of mode :math:`i` to a response spectrum is

.. math::

   R_i = r_i \, \frac{MPF_i \, S_a(T_i)}{\lambda_i}

with the modal participation factor :math:`MPF_i` and the eigenvalue :math:`\lambda_i`. Take :math:`MPF_i` and :math:`r_i` from the same call to :doc:`modalProperties` (with or without ``'-unorm'``); their product does not depend on the normalization. Scaling and combination of the modes are up to the user.

.. note::

   #. Call :doc:`eigen` and :doc:`modalProperties` first, and call both again after the state of a nonlinear model has changed: the command does not detect it and would apply the old mode shape.
   #. The mode shape is added to the committed displacements of the nodes of the element, and the response is the difference from the committed state. Nothing is committed, and time, loads and recorders are not affected.
   #. Without ``'-eps'`` the result is exact for linear elastic models. With a small ``eps`` the response is linearized about the committed state. Use it for nonlinear elastic materials and for ``PDelta`` or ``Corotational`` transformations. For materials with plasticity, hysteresis or damage the result has a meaning only if the material follows, in the direction of the mode, the tangent used by :doc:`eigen`. The command gives a warning if the response is not linear or does not follow the tangent stiffness; if it remains with a small ``eps``, the response to that mode is not unique.
   #. The command relies on the element and its materials returning to the last committed state. A few materials do not do it completely, such as the ``TDConcrete`` family with creep; use the command at the end of the analysis or in a separate model then. Responses that a material gives only for the committed state, such as the stress of some soil materials, are returned as zero.
   #. The command is not available for some bearings whose state cannot be restored: ``ElastomericBearingBoucWen`` (also ``Mod3d``), ``ElastomericBearingUFRP``, ``ElastomericX``, ``LeadRubberX``, ``HDR``, ``TripleFrictionPendulum`` and ``TripleFrictionPendulumX``.

.. warning::

   Quantities that are not linear in the displacements, such as the von Mises stress, cannot be combined over the modes. Combine their components, and compute them afterwards.

Example
^^^^^^^

Base moment of a two-storey cantilever under vertical load, for a constant spectral acceleration, combined with the SRSS rule:

.. literalinclude:: /_static/modalResponse/modal_response.py
   :language: python

Output::

   static moment 3000.0 Nm, after modalResponse 3000.0 Nm
   modal moments 41680.9 and 3319.1 Nm, SRSS 41812.8 Nm

.. seealso::

   :doc:`modalProperties`, :doc:`responseSpectrumAnalysis`, :doc:`eleResponse`

Command developed by: Salvatore Sessa (University of Naples Federico II).
