.. include:: sub.txt

========================
PeerNGAMotion TimeSeries
========================

.. _PeerNGAMotion:

.. warning::

   **Tcl / Xara interpreter only.** ``PeerNGAMotion`` is not registered in the standard OpenSeesPy Python interpreter. In Python, load downloaded PEER NGA records with :doc:`pathTs`.

This command constructs a ``TimeSeries`` object that retrieves a ground-motion record directly from the `PEER NGA strong-motion database <https://peer.berkeley.edu/research/databases>`_ over an internet connection.

Tcl syntax:

.. code-block:: tcl

   timeSeries PeerNGAMotion $tag $eqMotion $factor <-dT $dT> <-NPTS $nPts>

========================   ===========================================================================
``tag`` |int|              unique tag among ``TimeSeries`` objects
``eqMotion`` |str|         PEER NGA identifier string (earthquake name, station, and direction)
``factor`` |float|         scale factor applied to the data points (e.g., gravitational acceleration :math:`g`)
``dT`` |str|               optional variable name populated with the record time step :math:`\Delta t`
``nPts`` |str|             optional variable name populated with the number of data points in the record
========================   ===========================================================================

.. note::

   #. Linear interpolation is performed between adjacent sample points.
   #. Can be paired with records located by ``searchPeerNGA``.
   #. Requires an active internet connection.

Example
-------

.. code-block:: tcl

   timeSeries PeerNGAMotion 1 /BORREGO/A-ELC180 $G -dT dt -NPTS nPts
   timeSeries PeerNGAMotion 2 /BORREGO/A-ELC270 $G

.. seealso::

   :doc:`PeerMotion`, :doc:`pathTs`
