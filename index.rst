:hide_ai_links: true

.. OpenSeesPy documentation master file, created by
   sphinx-quickstart on Tue Sep 26 12:56:27 2017.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

.. include:: src/sub.txt

.. admonition:: The latest OpenSees-GRIT build and its associated documentation are maintained by
   :class: note

   .. image:: _static/grit/grit-logo-light.png
      :class: light-only grit-logo
      :alt: GRIT Engineering
      :target: https://grit.hr
      :width: 320px

   .. only:: shibuya

      .. image:: _static/grit/grit-logo-dark.png
         :class: dark-only grit-logo
         :alt: GRIT Engineering
         :target: https://grit.hr
         :width: 320px

   **GRIT Engineering**, Osijek, Croatia

   Prof. **Marin Grubišić**, MEng, PhD

   | E: `marin.grubisic@grit.hr <mailto:marin.grubisic@grit.hr>`_
   | W: `maringrubisic.com <https://maringrubisic.com>`_
   | L: `linkedin.com/in/mgrubisic <https://www.linkedin.com/in/mgrubisic/>`_

   Latest updates: **December 21, 2026.**

   For any updates, please submit a Pull Request: https://github.com/mgrubisic/OpenSeesPyDoc.

.. important::

   **openseespy-grit 3.8.7.1** (``OPS_VERSION 3.8.7.1-grit``) is an OpenSeesPy build made from the fork
   `mgrubisic/OpenSees-Master <https://github.com/mgrubisic/OpenSees-Master>`_ (tag `v3.8.7.1 <https://github.com/mgrubisic/OpenSees-Master/releases/tag/v3.8.7.1>`_).

   * **Platforms:** Windows (x86_64) and Linux (manylinux_2_28, x86_64).
   * **Python:** 3.11, 3.12, 3.13, 3.14 and 3.15.
   * **Package:** ``openseespy-grit``. It will be available on PyPI; it is currently being tested on `TestPyPI <https://test.pypi.org/project/openseespy-grit/>`_:

   .. code-block:: bash

      pip install -i https://test.pypi.org/simple/ openseespy-grit

   * The package uses the same import name (``openseespy``) as the official ``openseespy`` package, so do not install both in the same environment.


   OpenSeesPy is free for research, education, and internal use. Commercial redistribution of OpenSeesPy, such as, but not limited to, an application or cloud-based service that uses `import openseespy`, requires a license similar to that required for commercial redistribution of OpenSees.exe. 
   Contact `UC Berkeley <https://opensees.github.io/OpenSeesDocumentation/developer/license.html>`_ for commercial licensing details.

.. note::

   Questions including modelling issues and the use of OpenSeesPy,
   please post on `OpenSeesPy Forum <https://opensees.berkeley.edu/community/viewforum.php?f=12>`_.

   You are very welcome to contribute to OpenSeesPy with new command
   documents and examples
   by sending pull requests
   through `github pulls <https://github.com/mgrubisic/OpenSeesPyDoc/pulls>`_.

   For errors in this document, submit on 
   `github issues <https://github.com/mgrubisic/OpenSeesPyDoc/issues>`_.


========================
 The OpenSeesPy Library
========================
`OpenSeesPy`_ is a `Python 3`_ interpreter of `OpenSees`_.
A minimum script is shown below:

::

   # import OpenSeesPy
   import openseespy.opensees as ops

   # wipe model
   ops.wipe()

   # create model
   ops.model('basic', '-ndm', 2, '-ndf', 3)

   # print model
   ops.printModel()


.. toctree::
   :maxdepth: 1
   :numbered:
   :caption: Contents
      
   src/installation
   src/compile
   src/changelog
   src/modelcmds
   src/analysiscmds
   src/outputcmds
   src/utilitycmds
   src/fsicmds
   src/senscmds
   src/reliabilitycmds
   src/parallelcmds
   src/opensees_stko
   src/units
   src/solvers
   src/preprocessing
   src/postprocessing
   src/examples


   

.. raw:: html

   <div class="clustrmaps-widget">
     <script type="text/javascript" id="clustrmaps" src="https://cdn.clustrmaps.com/map_v2.js?cl=ffffff&w=70&t=n&d=SKQBbxa32RopNU9415W5PDNgdO0XjXnxv2wJdeH0CHw"></script>
   </div>
