.. OpenSeesPy documentation master file, created by
   sphinx-quickstart on Tue Sep 26 12:56:27 2017.
   You can adapt this file completely to your liking, but it should at least
   contain the root `toctree` directive.

.. include:: src/sub.txt

.. admonition:: Documentation maintained by
   :class: note

   **GRIT Engineering Ltd.** (Croatian: *GRIT inženjering d.o.o.*)

   | Osijek, Croatia
   | Contact person: Prof. Marin Grubišić, MEng, PhD
   | E-mail: `marin.grubisic@grit.hr <mailto:marin.grubisic@grit.hr>`_
   | Web: `maringrubisic.com <https://maringrubisic.com>`_
   | LinkedIn: `linkedin.com/in/mgrubisic <https://www.linkedin.com/in/mgrubisic/>`_
   | Phone: `+385 95 823 15 75 <tel:+385958231575>`_

   For any update to this documentation, the contact person is available at the e-mail address above.

.. important::

   **openseespy-grit 3.8.6** (``OPS_VERSION 3.8.6-grit``) is an OpenSeesPy build made from the fork
   `mgrubisic/OpenSees-Master <https://github.com/mgrubisic/OpenSees-Master>`_ (tag `v3.8.6 <https://github.com/mgrubisic/OpenSees-Master/releases/tag/v3.8.6>`_).

   * **Platforms:** Windows (x86_64) and Linux (manylinux_2_28, x86_64).
   * **Python:** 3.11, 3.12, 3.13, 3.14 and 3.15.
   * **Package:** ``openseespy-grit``. It will be available on PyPI; it is currently being tested on `TestPyPI <https://test.pypi.org/project/openseespy-grit/>`_:

   .. code-block:: bash

      pip install -i https://test.pypi.org/simple/ openseespy-grit

   * The package uses the same import name (``openseespy``) as the official ``openseespy`` package, so do not install both in the same environment.

.. important::

   Version |opspy_version| is released for Linux, Windows, and Mac (ARM64)!

   Python |python_version| is required.

   OpenSeesPy is on :doc:`src/pypi`.

   OpenSeesPy is free for research, education, and internal use. Commercial redistribution of OpenSeesPy, such as, but not limited to, an application or cloud-based service that uses `import openseespy`, requires a license similar to that required for commercial redistribution of OpenSees.exe. 
   Contact `UC Berkeley <https://opensees.github.io/OpenSeesDocumentation/developer/license.html>`_ for commercial licensing details. Contact Dr. Minjie Zhu (zhum@oregonstate.edu) for other questions.

.. note::

   `OpenSees Cloud <https://openseescloud.com>`_ is a SaaS implementation of OpenSees using cloud computing. Analyses run in the cloud on AWS while the front end integrates input, output, documentation, and a model viewer.

   `OpenSees Amazon Machine Image <https://aws.amazon.com/marketplace/pp/prodview-pfdzfieycxidk>`_ is a virtual machine that runs OpenSeesPy and OpenSeesMP with no additional compilation or installation required at low cost.

.. note::

   Questions including modeling issues and the use of OpenSeesPy,
   please post on `OpenSeesPy Forum <https://opensees.berkeley.edu/community/viewforum.php?f=12>`_.

   You are very welcome to contribute to OpenSeesPy with new command
   documents and examples
   by sending pull requests
   through `github pulls <https://github.com/zhuminjie/OpenSeesPyDoc/pulls>`_.

   For errors in this document, submit on 
   `github issues <https://github.com/zhuminjie/OpenSeesPyDoc/issues>`_.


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

============
 Developer
============

*Minjie Zhu*

| Instructor
| Civil and Construction Engineering
| Oregon State University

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
   src/preprocessing
   src/postprocessing
   src/examples


   

.. raw:: html

   <script type='text/javascript' id='clustrmaps' src='//cdn.clustrmaps.com/map_v2.js?cl=ffffff&w=70&t=n&d=SKQBbxa32RopNU9415W5PDNgdO0XjXnxv2wJdeH0CHw'></script>
