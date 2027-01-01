.. include:: sub.txt

=====================
PeerMotion TimeSeries
=====================

.. _PeerMotion:

.. warning::

   **Tcl / Xara interpreter only.** ``PeerMotion`` is not registered in the standard OpenSeesPy Python interpreter. In Python, download ground-motion records locally (or via ``eqsig`` / PEER NGA West2) and load them with :doc:`pathTs`.

This command constructs a ``TimeSeries`` object similar to :doc:`pathTs`, except that the ground-motion record is fetched over the internet from the original PEER strong-motion database.

Tcl syntax:

.. code-block:: tcl

   timeSeries PeerMotion $tag $eqMotion $station $type $factor <-dT $dT> <-nPTS $nPts>

========================   ===========================================================================
``tag`` |int|              unique tag among ``TimeSeries`` objects
``eqMotion`` |str|         PEER name for the earthquake
``station`` |str|          combination of PEER abbreviated station name and component direction
``type`` |str|             ``-ACCEL`` or ``-DISP`` depending on whether acceleration or displacement records are requested
``factor`` |float|         scale factor applied to the data points (e.g., gravitational acceleration :math:`g` for acceleration records)
``dT`` |str|               optional variable name populated with the record time step :math:`\Delta t`
``nPts`` |str|             optional variable name populated with the number of data points in the record
========================   ===========================================================================

.. note::

   #. Linear interpolation is performed when domain time falls between recorded sample points.
   #. Requires an active internet connection.

Example
-------

.. code-block:: tcl

   timeSeries PeerMotion 1 BORREGO A-ELC180 -ACCEL $G -dT dt -NPTS nPts
   timeSeries PeerMotion 2 BORREGO A-ELC270 -ACCEL $G

.. seealso::

   :doc:`PeerNGAMotion`, :doc:`pathTs`
