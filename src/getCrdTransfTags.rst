.. include:: sub.txt

==========================
 getCrdTransfTags Command
==========================

.. function:: getCrdTransfTags()
   :noindex:

   This command returns a list of the tags of all the coordinate transformations (created with the :doc:`geomTransf` command) in the model.

Example
^^^^^^^

The following example creates three coordinate transformations, then sets the variable **allTags** to the list of their tags and prints it.

.. code-block:: python

   ops.model('basic', '-ndm', 3, '-ndf', 6)
   ops.geomTransf('Linear', 1, 0, -1, 0)
   ops.geomTransf('Linear', 2, 0, -1, 0)
   ops.geomTransf('PDelta', 3, 1, 0, 0)
   allTags = ops.getCrdTransfTags()
   print(allTags)

Code Developed by: **fmk**
