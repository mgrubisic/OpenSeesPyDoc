.. include:: sub.txt

==========================
 sensSectionForce command
==========================

.. function:: sensSectionForce(eleTag, <secNum>, dof, paramTag)

   Returns the current section force sensitivity to a parameter at a specified element and section.

   ========================   ===========================================================================
   ``eleTag`` |int|           element tag
   ``secNum`` |int|           section number (optional)
   ``dof`` |int|              specific dof at the element (1 through element force ndf)
   ``paramTag`` |int|         parameter tag
   ========================   ===========================================================================

.. note::

   The command returns one number, the sensitivity of the section force ``dof``. Up to version 3.8.7.1 of ``openseespy-grit`` it returned a list; scripts that used ``sensSectionForce(...)[0]`` must drop the ``[0]`` with later versions (`#1901 <https://github.com/OpenSees/OpenSees/pull/1901>`__). A ``dof`` out of range or a parameter that does not exist is then reported as an error (`#1902 <https://github.com/OpenSees/OpenSees/pull/1902>`__).
