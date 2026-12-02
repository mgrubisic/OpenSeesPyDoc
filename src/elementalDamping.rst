.. include:: sub.txt

=================
 damping Command
=================

.. function:: damping(dampingType, dampingTag, *args)
   :noindex:

   This command is used to construct a Damping object, a damping model that is assigned to elements. Unlike Rayleigh damping, a damping object can give, for example, a damping ratio that is nearly constant over a range of frequencies.

   ========================   ============================================
   ``dampingType`` |str|      type of damping
   ``dampingTag`` |int|       unique tag among damping objects
   ``arg1 arg2 ...`` |list|   arguments that depend on the type of damping
   ========================   ============================================

The following subsections contain information about **dampingType** and the arguments required for each:

.. toctree::
   :maxdepth: 1

   UniformDamping
   URDDamping
   SecStifDamping

Assigning damping to elements
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

A damping object is assigned to an element with the ``-damp dampingTag`` option at the end of the **element** command, e.g.:

The elements that accept the ``-damp`` option include **elasticBeamColumn**, **dispBeamColumn**, **forceBeamColumn**, **zeroLength**, **quad**, **stdBrick**, **ShellMITC4**, **ShellDKGQ**, **ShellDKGT**, **ShellNLDKGQ**, **ShellNLDKGT** and **ASDShellQ4**.

A damping object can also be assigned to a group of elements with the ``-damp dampingTag`` option of the :doc:`region` command:

.. note::

   #. The damping objects have common options ``-activateTime Ta`` and ``-deactivateTime Td``, the times at which the damping starts and stops acting, and an option to scale the damping by the value of a time series. This option is written ``-factor tsTag``.
   #. The damping is in addition to any Rayleigh or modal damping in the model.

Example
^^^^^^^

The following example creates a uniform damping of **5%** between **1.0** and **100.0** Hz, and assigns it to elements **1** to **10**.

.. code-block:: python

   ops.damping('Uniform', 1, 0.05, 1.0, 100.0)
   ops.region(1, '-eleRange', 1, 10, '-damp', 1)
