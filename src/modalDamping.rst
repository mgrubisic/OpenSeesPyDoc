.. include:: sub.txt

=============================
 modalDamping command
=============================

.. function:: modalDamping(*factors)
              modalDampingQ(*factors)

   Set the modal damping factor of each mode. :func:`eigen` must be called before. If only one value is given, it is used for all the modes; if fewer values than modes are given, the remaining modes have no damping. ``modalDamping`` adds the modal damping matrix to the tangent matrix as well as the damping forces to the right-hand side, while ``modalDampingQ`` only adds the damping forces to the right-hand side, as in Perform3D, and leaves the tangent unchanged (it always requires iteration at every step, so a linear algorithm or an explicit integrator will not give the correct result).

   ========================   ===========================================================================
   ``factors`` |listf|        damping ratio of each mode, e.g. 0.05 for 5%.
   ========================   ===========================================================================
