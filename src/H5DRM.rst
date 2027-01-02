.. include:: sub.txt

=============
H5DRM Pattern
=============

.. _H5DRM:

.. important::

   **HDF5 build required (``_H5DRM``).** In OpenSees-GRIT (development ``master`` after v3.8.7.1), the ``H5DRM`` load pattern is registered in **both** the Python interpreter (``ops.pattern('H5DRM', ...)``, alias ``'h5drm'``) and the Tcl interpreter whenever OpenSees / OpenSeesPy is compiled with HDF5 support (``_H5DRM``). Standard upstream OpenSeesPy builds without HDF5 do not expose ``H5DRM``.

This command constructs an H5DRM load pattern, which performs an earthquake time-history analysis using the Domain Reduction Method (DRM) [Abell2021]_.

The H5DRM pattern implements the DRM using the HDF5-based H5DRM data format. It directly reads the dataset, performs node matching, identifies the connecting elements, and applies the equivalent nodal forces with linear interpolation of displacements and accelerations in time.

.. function:: pattern('H5DRM', patternTag, fileName, <factor>, <crd_scale>, <distance_tolerance>, <do_coordinate_transformation>, <T00, ..., T22, x00, x01, x02>)
   :noindex:

Tcl syntax:

.. code-block:: tcl

   pattern H5DRM $patternTag $fileName $factor $crd_scale $distance_tolerance $do_coordinate_transformation $T00 $T01 $T02 $T10 $T11 $T12 $T20 $T21 $T22 $x00 $x01 $x02

Python syntax (OpenSees-GRIT HDF5 build):

.. code-block:: python

   ops.pattern('H5DRM', patternTag, fileName, factor, crd_scale, distance_tolerance,
               do_coordinate_transformation,
               T00, T01, T02, T10, T11, T12, T20, T21, T22,
               x00, x01, x02)

=======================================   ====================================================================================================
``patternTag`` |int|                      unique tag among load patterns
``fileName`` |str|                        path to the H5DRM dataset (in quotes)
``factor`` |float|                        scale factor applied to DRM dataset displacements and accelerations
``crd_scale`` |float|                     scale factor applied to ``(x, y, z)`` coordinates of dataset points (e.g., for unit conversion)
``distance_tolerance`` |float|            tolerance for matching DRM points to FE mesh nodes (choose similar to node spacing near the DRM boundary)
``do_coordinate_transformation`` |int|    ``1`` to apply a coordinate transformation to dataset ``(x, y, z)`` coordinates before matching; ``0`` otherwise
``T00 ... T22`` |float|                   nine components of the 3x3 transformation matrix, row by row (``T00, T01, T02, T10, ..., T22``)
``x00, x01, x02`` |float|                 ``x``, ``y``, and ``z`` location of the top-center node of the DRM box after transformation
=======================================   ====================================================================================================

.. note::

   #. In the Tcl parser all 18 parameters are required (even when ``do_coordinate_transformation`` is ``0``). In OpenSees-GRIT's Python parser (``OPS_H5DRMLoadPattern``), ``factor`` (default ``1.0``), ``crd_scale`` (default ``1.0``), ``distance_tolerance`` (default ``1e-3``), ``do_coordinate_transformation`` (default ``0``), and the 12 transformation/origin parameters default to the identity transform if omitted.
   #. Datasets in the H5DRM format can be generated natively for 1D crust models with `ShakerMaker <https://shakermaker.readthedocs.io/en/latest/>`_ or constructed from other seismological codes in Python using ``h5py``.
   #. Support for ``loadConst`` with H5DRM was added in OpenSees PR `#1761 <https://github.com/OpenSees/OpenSees/pull/1761>`__.

Coordinate Transformation
-------------------------

Because H5DRM datasets are designed to be shared across models, the dataset coordinate system is generally unrelated to the local-scale FE model coordinate system. The transformation is applied to the DRM boundary point coordinates *before* node matching:

.. figure:: /_static/H5DRM/drm-doc-01-transformation.png
   :align: center
   :figclass: align-center

   H5DRM coordinate transformation from dataset coordinates to local FE model coordinates.

Free-Field Example
------------------

Checking free-field site response when the DRM dataset matches the local soil column (producing approximately zero outgoing waves) is a recommended verification step before adding a structure.

.. figure:: /_static/H5DRM/drm-example-01-mesh.png
   :align: center
   :figclass: align-center

   Example free-field DRM finite element mesh (:math:`40\text{ m} \times 40\text{ m} \times 15\text{ m}` DRM box).

.. figure:: /_static/H5DRM/drm-example-02-site-motions.png
   :align: center
   :figclass: align-center

   Expected free-field surface response at the site.

Example Tcl command:

.. code-block:: tcl

   pattern H5DRM 3 "santiago1.h5drm" 1.0 1000.0 0.001 1   0.0 1.0 0.0 1.0 0.0 0.0 0.0 0.0 -1.0   0.0 0.0 0.0

References
----------

.. [Abell2021] Abell, J. A., Crempien, J. G. F., and Recabarren, M. (2021). "ShakerMaker: A framework that simplifies the simulation of seismic ground-motions." *SoftwareX*, 17, 100911. https://doi.org/10.1016/j.softx.2021.100911

Code developed by: José Antonio Abell (UANDES).

.. seealso::

   :doc:`DRM`, :doc:`uniformExcitation`, :doc:`multiExcitation`
