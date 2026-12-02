.. include:: sub.txt

========================================
 Universal Rate-Dependent (URD) Damping
========================================

.. function:: damping('URD', dampingTag, n, freq1, lossFactor1, ..., freqn, lossFactorn, '-tol', tol, '-iter', maxIter, '-activateTime', Ta, '-deactivateTime', Td, '-factor', tsTag, '-print')
   :noindex:

   This command is used to construct a universal rate-dependent damping model, which can approximate an arbitrary relationship between damping and frequency [1]_.

   Two ways to define URD damping are provided.

   **Approach 1**  Only the target loss factor distribution is used. The command will calculate the best approximation using the least-squares approach. More details are provided in `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_.

   =======================   ==============================================================================================================================================
   ``dampingTag`` |int|      unique tag among damping objects
   ``n`` |int|               number of frequency - loss factor pairs
   ``freqj`` |float|         frequency of the **j** th pair, in cycles per unit time (e.g. Hz)
   ``lossFactorj`` |float|   loss factor at the **j** th frequency
   ``tol`` |float|           tolerance (relative error) used when calculating the best approximation (optional: default = 0.05)
   ``maxIter`` |int|         maximum number of iterations used when calculating the best approximation (optional: default = 100)
   ``Ta`` |float|            time at which the damping starts to act (optional: default = 0.0)
   ``Td`` |float|            time at which the damping stops acting (optional: default = no end)
   ``tsTag`` |int|           tag of a time series whose value scales the damping over time (optional). The option is **-factor**
   ``-print`` |str|          print the optimal parameters calculated for the URD damping (optional)
   =======================   ==============================================================================================================================================

   

.. note::

   The loss factor can be set to twice the viscous damping ratio. For example, if a viscous damping ratio of 0.05 is to be used, then the loss factor would be 2 * 0.05 = 0.1.
   
   According to `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_ , the following commands are equivalent.
   
**Approach 2**  Optimal parameters for URD damping are used. These parameters may be obtained using Matlab and other software to achieve the best approximation. More details are provided in `reference [1] <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_.

.. code-block:: python

   ops.damping('URDbeta', dampingTag, nc, fc_1, beta_1, ..., fc_nc, beta_nc, '-activateTime', Ta, '-deactivateTime', Td, '-factor', tsTag)

====================   ==============================================================================================================================================
``dampingTag`` |int|   unique tag among damping objects
``nc`` |int|           number of terms of the vector **beta_opt**
``fc_j`` |float|       the **j** th cutoff frequency, in cycles per unit time (e.g. Hz)
``beta_j`` |float|     the **j** th term of the adjustment factor **beta_opt**
``Ta`` |float|         time at which the damping starts to act (optional: default = 0.0)
``Td`` |float|         time at which the damping stops acting (optional: default = no end)
``tsTag`` |int|        tag of a time series whose value scales the damping over time (optional). The option is **-factor**
====================   ==============================================================================================================================================
   
.. note::
    
    The loss factor at frequency `f` is:
    
    .. figure:: /_static/URDDamping/URDbetaDamping.png
        :align: center
        :width: 300px
        :figclass: align-center    
    

    

Example
^^^^^^^

The following shows several examples to construct universal rate-dependent damping models with different target damping-frequency relation.

 .. figure:: /_static/URDDamping/URDdamping.jpg
     :align: center
     :width: 600px
     :figclass: align-center

     URD Damping

     

**Code Developed by**: `Yuan Tian <https://ytian.pro>`_ (University of Science and Technology Beijing), Yuli Huang and `Xinzheng Lu <http://www.luxinzheng.net/english.htm>`_ (Tsinghua University).

**References**

.. [1] Tian Y, Fei Y, Huang Y, Lu X. 2022. `A universal rate-dependent damping model for arbitrary damping-frequency distribution <https://www.researchgate.net/publication/358212097_A_universal_rate-dependent_damping_model_for_arbitrary_damping-frequency_distribution>`_. `Engineering Structures`, 255: 113894. `http://dx.doi.org/10.1016/j.engstruct.2022.113894 <http://dx.doi.org/10.1016/j.engstruct.2022.113894>`_ (Available examples at: `http://pan.ustb.edu.cn/l/NHfFBB <http://pan.ustb.edu.cn/l/NHfFBB>`_ )
