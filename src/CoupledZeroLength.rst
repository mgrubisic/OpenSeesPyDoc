.. include:: sub.txt

=========================
CoupledZeroLength Element
=========================

.. function:: element('CoupledZeroLength', eleTag,*eleNodes, dirn1, dirn2, matTag, <'-doRayleigh', rFlag>)
   :noindex:

   ===================================   ===========================================================================
   ``eleTag`` |int|                      unique element object tag
   ``eleNodes`` |listi|                  a list of two element nodes
   ``dirn1``  ``dirn2`` |int|            the two directions, 1 through ndof.
   ``matTag`` |int|                      tag associated with previously-defined UniaxialMaterial
   ``'-doRayleigh', rFlag`` |int|        optional (also accepted positionally as ``rFlag``), default = ``0``:

                                         * ``rFlag`` = 0: NO RAYLEIGH DAMPING (default)
                                         * ``rFlag`` = 1: include Rayleigh damping

   ===================================   ===========================================================================

.. seealso::


   `Notes <http://opensees.berkeley.edu/wiki/index.php/CoupledZeroLength_Element>`_
