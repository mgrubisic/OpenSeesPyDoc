.. include:: sub.txt

===================
LeadRubberY Element
===================

This command constructs a 3D 2-node, 12-DOF ``LeadRubberY`` lead-rubber seismic isolation bearing element (ported from Xara, extending :doc:`LeadRubberX` with the 2023 Ya-Heng Yang refinements to critical buckling capacity and reduced-area buckling degradation).

.. function:: element('LeadRubberY', eleTag, *eleNodes, Fy, alpha, Gr, Kbulk, D1, D2, ts, tr, n, <<x1, x2, x3>, y1, y2, y3>, <kc>, <PhiM>, <ac>, <sDratio>, <m>, <cd>, <tc>, <qL>, <cL>, <kS>, <aS>, <tag1>, <tag2>, <tag3>, <tag4>, <tag5>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  list of two element nodes
   ``Fy`` |float|                        characteristic / yield strength parameter
   ``alpha`` |float|                     post-yield stiffness ratio
   ``Gr`` |float|                        rubber shear modulus
   ``Kbulk`` |float|                     rubber bulk modulus
   ``D1`` |float|                        lead-core (internal) diameter
   ``D2`` |float|                        outer bonded rubber diameter
   ``ts`` |float|                        single steel shim thickness
   ``tr`` |float|                        single rubber layer thickness
   ``n`` |int|                           number of rubber layers
   ``x1, x2, x3`` |float|                optional global vector defining local x-axis (axial)
   ``y1, y2, y3`` |float|                optional global vector defining local y-axis (shear)
   ``kc`` |float|                        cavitation parameter (optional, default ``10.0``)
   ``PhiM`` |float|                      cavitation damage parameter (optional, default ``0.5``)
   ``ac`` |float|                        cavitation strength reduction parameter (optional, default ``1.0``)
   ``sDratio`` |float|                   shear distance ratio from iNode (optional, default ``0.5``)
   ``m`` |float|                         element mass (optional, default ``0.0``)
   ``cd`` |float|                        viscous damping coefficient (optional, default ``0.0``)
   ``tc`` |float|                        rubber cover thickness (optional, default ``0.0``)
   ``qL, cL, kS, aS`` |float|            lead-core heating parameters (optional, SI defaults)
   ``tag1`` .. ``tag5`` |int|            optional behavior flags: cavitation, buckling variation, horizontal stiffness variation, vertical stiffness variation, and lead-core heating degradation (default ``0``)
   ===================================   ===========================================================================

Key differences from :doc:`LeadRubberX`
---------------------------------------

* **Zero-displacement buckling load:** uses the modified low-strain shear modulus estimate (:math:`F_{cr} = -\sqrt{(1.5 P_e)(1.5 G A_s)}`, reflecting rubber shear modulus at 25 % shear strain rather than 100 %).
* **Reduced-area buckling transition:** smooth piecewise degradation for intermediate overlap ratios :math:`0 < A_r / A < 0.6` (:math:`F_{cr,n} = F_{cr}(0.667 A_r / A + 0.2)`), avoiding abrupt jumps near the 20 % floor.
* Registered separately in ``FEM_ObjectBrokerAllClasses`` (``ELE_TAG_LeadRubberY``) with full ``sendSelf``/``recvSelf`` support.

.. seealso::

   :doc:`LeadRubberX`, :doc:`ElastomericX`, :doc:`TripleFrictionPendulumX`
