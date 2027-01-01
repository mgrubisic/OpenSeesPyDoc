.. include:: sub.txt


==================
printModel command
==================

.. function:: printModel(<'-JSON'>, <'-file', filename>, <'-node', <'-flag', flag>, *nodes>, <'-ele', <'-flag', flag>, *eles>)

   This command is used to print output to screen or file.

   ===========================   =====================================================================================================================================================
   ``filename`` |str|            name of file to which output is sent; by default, prints to standard error (optional)
   ``'-JSON'`` |str|             print the model in JSON format (optional)
   ``'-node'`` |str|             print node information (optional)
   ``'-ele'`` |str|              print element information (optional)
   ``'-flag', flag`` |int|       integer flag passed to the ``print()`` method, depending on the node or element type (optional)
   ``nodes`` |listi|             list of node tags to print; if omitted after ``'-node'``, prints all nodes (optional)
   ``eles`` |listi|              list of element tags to print; if omitted after ``'-ele'``, prints all elements (optional)
   ===========================   =====================================================================================================================================================

.. note::

   This command was called ``print`` in Tcl. Since ``print`` is a built-in function in Python, it is renamed to ``printModel``.
