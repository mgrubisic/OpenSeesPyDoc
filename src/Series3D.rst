.. include:: sub.txt

===========================
 Series3D Material Wrapper
===========================

.. function:: nDMaterial('Series3D', matTag, tag1, tag2, ..., tagN, <'-weights', w1, w2, ..., wN>, <'-maxIter', maxIter>, <'-relTol', relTol>, <'-absTol', absTol>, <'-verbose'>)
   :noindex:

   This command is used to construct a Series3D material object. It is a wrapper that imposes an iso-stress condition to an arbitrary number of previously-defined 3D nDMaterial objects

   Theory
   """"""

   This model imposes a minimal kinematic constraint on the sub-materials such that the macro-scopic strain tensor :math:`\varepsilon_{m}` (i.e. the strain tensor of the wrapper Series3D material) is equal to the volumetric average of the micro-scopic strain tensors :math:`\varepsilon_{i}` (i.e. the strain tensors of each sub-material)

   .. math::
      \varepsilon_{m} = \frac{1}{V} \int_{V} \varepsilon_{i} \,dV
      :label: eq_1

   The above equation can be rewritten as a weighted sum

   .. math::
      \varepsilon_{m} = \sum_{i=1}^{n} \varepsilon_{i}w_{i}
      :label: eq_2

   where the weight :math:`w_{i}` is the volume fraction of the i\ :sup:`th`\  sub-material.
   Imposing the constraint in :eq:`eq_2` is equivalent to impose forces on each sub-material proportional to each material's volume fraction:

   .. math::
      F = C\begin{bmatrix} w_1 & w_2 & ... & w_n \end{bmatrix}
      :label: eq_3

   But the force acting on each volume fraction (with its own sub-material) is

   .. math::
      F_i = V\sigma_iw_i
      :label: eq_4

   therefore, the following equality can be written

   .. math::
      F = C\begin{bmatrix} w_1 & w_2 & ... & w_n \end{bmatrix} = V\begin{bmatrix} \sigma_1w_1 & \sigma_2w_2 & ... & \sigma_nw_n \end{bmatrix}
      :label: eq_5

   which shows that :eq:`eq_2` actually imposes an iso-stress condition on each sum-material

   .. math::
      \frac{C}{V} = \sigma_m = \sigma_1 = \sigma_2 = ... = \sigma_n
      :label: eq_6

   ==================================   ===============================================================================================
   ``matTag`` |int|                     unique tag identifying this series material wrapper
   ``tag1 tag2 ... tagN`` N |integer|   unique tags identifying previously defined nD materials
   ``w1 w2 ... wN`` N |float|           weight factors, optional. If not defined, they will be assumed all equal to 1
   ``-maxIter`` |str|                   string keyword to specify a user-defined maximum number of iterations
   ``maxIter`` |int|                    maximum number of iterations to impose the iso-stress condition, optional, default = 10
   ``-relTol`` |str|                    string keyword to specify a user-defined relative stress tolerance for the iso-stress condition
   ``relTol`` |float|                   relative stress tolerance for the iso-stress condition, optional, default = 1.0e-4
   ``-absTol`` |str|                    string keyword to specify a user-defined absolute stress tolerance for the iso-stress condition
   ``absTol`` |float|                   absolute stress tolerance for the iso-stress condition, optional, default = 1.0e-8
   ``-verbose`` |str|                   string keyword to activate print of debug information
   ==================================   ===============================================================================================

Usage Notes
^^^^^^^^^^^

.. admonition:: Limitations

   * The only material formulation for the Series3D material object is "ThreeDimensional".
   * The only material formulation allowed for the sub-material objects is "ThreeDimensional".

.. admonition:: Responses

   * All responses available for the nDMaterial object: **stress** (or **stresses**), **strain** (or **strains**), **tangent** (or **Tangent**), **TempAndElong**.
   * **material** **matId** ... : use the **material** keyword followed by the 1-based index of the sub-material (and followed by the desired response) to forward the request to the matId sub-material.
   * **homogenized** ... : use the **homogenized** keyword followed by the desired response to forward the request to all sub-materials, and to compute its weighted average.

Example
^^^^^^^

| A simple example to validate the Series3D material. First material is twice as stiff as the second one. All weights are assumed equal to 1.
| The expected results are:

* equal stress 
* additive strain
* strain in the soft material twice as large as the strain in the stiff material

.. code-block:: python

   # the 2D model
   ops.wipe()
   ops.model('basic', '-ndm', 2, '-ndf', 2)

   # 2 young's moduli
   E1 = 30000.0
   E2 = E1 * 0.5

   # 2 elastic materials
   ops.nDMaterial('ElasticIsotropic', 1, E1, 0.2)
   ops.nDMaterial('ElasticIsotropic', 2, E2, 0.2)

   # the Series3D wrapper using all weights = 1
   ops.nDMaterial('Series3D', 3, 1, 2)

   # a triangle
   ops.node(1, 0, 0)
   ops.node(2, 1, 0)
   ops.node(3, 0, 1)
   ops.nDMaterial('PlaneStress', 100, 3)
   ops.element('tri31', 1, 1, 2, 3, 1.0, 'PlaneStress', 100)

   # fixity
   ops.fix(1, 1, 1)
   ops.fix(2, 0, 1)
   ops.fix(3, 1, 0)

   # a simple ramp
   ops.timeSeries('Linear', 1)

   # imposed macroscopic strain in XX component
   em = 0.01
   ops.pattern('Plain', 1, 1)
   ops.sp(2, 1, em)

   # solve
   ops.constraints('Transformation')
   ops.numberer('Plain')
   ops.system('FullGeneral')
   ops.test('NormDispIncr', 1.0e-6, 10, 0)
   ops.algorithm('Newton')
   ops.integrator('LoadControl', 1.0)
   ops.analysis('Static')
   ops.analyze(1)

   # check responses
   print('Checking responses')
   Sm = ops.eleResponse(1, 'material', 1, 'stress')[0]
   S1 = ops.eleResponse(1, 'material', 1, 'material', 1, 'stress')[0]
   S2 = ops.eleResponse(1, 'material', 1, 'material', 2, 'stress')[0]
   SmHom = ops.eleResponse(1, 'material', 1, 'homogenized', 'stress')[0]
   print('Sm = S1 = S2 = SmHom ->', Sm, S1, S2, SmHom, '(stresses are equal)')
   Em = ops.eleResponse(1, 'material', 1, 'strain')[0]
   E1s = ops.eleResponse(1, 'material', 1, 'material', 1, 'strain')[0]
   E2s = ops.eleResponse(1, 'material', 1, 'material', 2, 'strain')[0]
   print('Em = E1 + E2 ->', Em, E1s, E2s, '(strains are additive since w1=w2=1)')

Code Developed by: **Massimo Petracca** at ASDEA Software, Italy.
