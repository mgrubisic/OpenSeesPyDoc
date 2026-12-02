.. include:: sub.txt

=================================
 TripleFrictionPendulumX Element
=================================

.. function:: element('TripleFrictionPendulumX', eleTag, iNode, jNode, Tag1, Tag2, vertMatTag, rotZMatTag, rotXMatTag, rotYMatTag, kpFactor, kTFactor, kvFactor, Mu1, Mu2, Mu3, L1, L2, L3, d1_star, d2_star, d3_star, b1, b2, b3, t2, t3, W, uy, kvt, minFv, Tol, refPressure1, refPressure2, refPressure3, Diffusivity, Conductivity, Temperature0, rateParameter, kTmodels, unit)
   :noindex:

   This command is used to construct the TripleFrictionPendulumX element [KimConstantinou2022]_ [KimConstantinou2023]_ [KimConstantinou2024]_ object, which is an extension of the TripleFrictionPendulum element [DaoEtAl2013]_ with added capability for accounting for heating effects on the frictional behavior of triple friction pendulum isolators. The horizontal behavior of the element is achieved by the series model, which consists of properly combined hysteretic/frictional and multidirectional gap elements.  

   Three main modifications in the TripleFrictionPendulumX element include: 1) computation of the displacement and velocity histories at each of the four sliding interfaces of the isolator, 2) computation of the temperature history at each sliding interface, and 3) accounting for the dependency of the coefficient of friction on the instantaneous temperature at each sliding interface.  The factorized friction model used in OpenSees element FPBearingPTV [KumarEtAl2015]_ is used to account for the effects of pressure, velocity, and temperature on the friction coefficients at each sliding surfaces, with the latter effect expanded to include more possible friction-temperature laws. In OpenSees element FPBearingPTV, the friction coefficient is given by equations (1) to (4) in which :math:`\mu_{ref}` is the reference high speed coefficient of friction at the initial time :math:`t = 0`, initial temperature :math:`T_{0} = 20℃` and initial pressure :math:`p_{0}`, :math:`a` is velocity rate parameter :math:`(= 100sec/m)`, :math:`p` is the apparent pressure, and :math:`v` is the amplitude of the velocity.

   .. math::

         \mu(p,v,T)=\mu_{ref} k_{p} k_{v} k_{T} 　　　　　　(1)

         k_{p}=0.7^{0.02(p-p_{0})} 　　　　　　(2)

         k_{v}=1-0.5e^{-av} 　　　　　　(3)

         k_{T}=0.79(0.7^{0.02T}+0.40) 　　　　　　(4)

   In the TripleFrictionPendulumX element, the temperature-dependency of the friction coefficient was expanded beyond the single case described by equation (4).  Specifically, two additional cases were added, described by equations (5) and (6).  Figure 1 depicts the coefficient :math:`k_T` as function of temperature for the three cases.  In the three cases, the value of coefficient :math:`k_T` drops from the unity at the normal temperature to 1/3, 1/2 or 2/3 at approximately the temperature of :math:`200℃`.

   .. math::

         k_{T}=0.84(0.7^{0.0085T}+0.25) 　　　　　(5)

         k_{T}=0.97(0.7^{0.029T}+0.22) 　　　　　(6)

   .. figure:: /_static/TripleFrictionPendulumX/FIGURE1.jpg
      :align: center
      :figclass: align-center
      :width: 700

      **Figure 1. Friction Coefficient-Temperature Relationships in TripleFrictionPendulumX element**

   The existing element TripleFrictionPendulumX-version 1 is based on a theory in which the concave plates of the isolator are assumed to be infinite in thickness.  The new version (version 2.0) of the TripleFrictionPendulumX element provides an option for specifying finite thickness (the thicknesses may be the same or may be different) for both concave plates, which are presumed to be bounded by an insulating medium (for example, the case of a steel plate on a concrete foundation).  Finite thickness, and particularly small thickness over an insulated medium, causes an increase in temperature [KimConstantinou2024]_.  Figure 2 illustrates the two options of heat conduction theories for temperature calculations at the sliding surfaces and over the depth of the concave plates.  

   .. comment (figure FIGURE2.jpg omitted: file too large, see the official OpenSees documentation)
      :align: center
      :figclass: align-center
      :width: 700

      **Figure 2. Options of heat conduction solutions for temperature calculations at sliding surface and at depth in TripleFrictionPendulumX element; (a) Theory based indefinite half space, (b) Theory based on plates of finite depth over insulated space.**

   The updated recorder “Parameters” of the element provides options to obtain histories of temperature at the two main sliding surfaces and over depth based on two different heat conduction solutions.

   For more information about the element formulation, please refer to the references at the end of this page.

   .. figure:: /_static/TripleFrictionPendulumX/FIGURE3.jpg
      :align: center
      :figclass: align-center
      :width: 700

      **Figure 3. Geometry of Triple FP bearing in accordance with OpenSees Commands**

   ==================================================================   ====================================================================================================================================================================================================================================================================================================================
   ``eleTag`` |int|                                                     Unique element object tag.
   ``iNode jNode`` |integer| |integer|                                  End nodes.
   ``Tag1`` |int|                                                       :math:`1`: for Approach 1 (suitable for all types of analysis) :math:`0`: for Approach 2 (1D displacement control analysis only)
   ``Tag2`` |int|                                                       :math:`1`: for heat conduction theory for indefinite half space and indefinite heat source at the surface :math:`2`: for heat conduction theory of heated plate of finite depth over insulated space and indefinite heat source at the surface
   ``vertMatTag`` |float|                                               Pre-defined material tag for compression behavior of the bearing.
   ``rotZMatTag rotXMatTag rotYMatTag`` |integer| |integer| |integer|   Pre-defined material tags for rotational behavior about 3-axis, 1-axis and 2-axis, respectively.
   ``kpFactor`` |int|                                                   :math:`1`: if the coefficient of friction is a function of instantaneous axial pressure. :math:`k_{p}=0.7^{0.02(p-p_{0})}`
   ``kTFactor`` |int|                                                   :math:`1`: if the coefficient of friction is a function of instantaneous temperature at the sliding surface.
   ``kvFactor`` |int|                                                   :math:`1`: if the coefficient of friction is a function of instantaneous velocity at the sliding surface. :math:`k_{v}=1-0.5e^{-av}`
   ``Mu1 Mu2 Mu3`` |float| |float| |float|                              Reference friction coefficients, :math:`\mu_i`
   ``L1 L2 L3`` |float| |float| |float|                                 Effective radii, :math:`L_i = R_i – h_i`
   ``d1_star d2_star d3_star`` |float| |float| |float|                  Actual displacement capacity of sliding interfaces. :math:`d_i^* = L_i/R_i·d_i`, :math:`d_i` = Nominal displacement capacity of each sliding interface. Displacement limit of the bearing is :math:`u_{limit} = 2d_1^* + d_2^* + d_3^* + b_2^*/2`, where :math:`b_2` is a diameter of rigid slider.
   ``b1 b2 b3`` |float| |float| |float|                                 Diameters of the rigid slider and the two inner slide plates.
   ``t2 t3`` |float| |float|                                            Thicknesses of concave plates. (Typical values are 50mm or larger).
   ``W`` |float|                                                        Axial force used for the first trial of the first analysis step.
   ``uy`` |float|                                                       Lateral displacement at which sliding initiates at a sliding interface (effective “yield displacement”). Recommended value = :math:`0.025` to :math:`1 mm`. Smaller values may cause convergence problem or may slow the program execution.
   ``kvt`` |float|                                                      Tension stiffness :math:`k_{vt}` of the bearing. Use a small, non-zero value to avoid numerical problems.
   ``minFv (≥ 0)`` |float|                                              Minimum vertical compression force in the bearing used for computing the horizontal tangent stiffness matrix from the normalized tangent stiffness matrix of the element.
   ``Tol`` |float|                                                      Relative tolerance for checking the convergence of the element. Recommended value = :math:`10^{-10}` to :math:`10^{-3}`
   ``refPressure1 refPressure2 refPressure3`` |float| |float| |float|   Reference axial pressures (the bearing pressure under static loads)
   ``Diffusivity`` |float|                                              Thermal diffusivity of steel (unit: :math:`m^2/sec`). (:math:`= 0.444·10^{-5}` for stainless steel)
   ``Conductivity`` |float|                                             Thermal conductivity of steel (unit: :math:`W/m℃`). (:math:`= 18` for stainless steel)
   ``Temperature0`` |float|                                             Initial temperature (:math:`℃`). Use :math:`20℃` as model of friction-temperature is based on :math:`20℃`.
   ``rateparameter`` |float|                                            Parameter in relationship of coefficient of friction and sliding velocity. (unit: :math:`sec/m`, :math:`100sec/m` is used normally)
   ``kTmodel`` |int|                                                    Temperature-dependent friction models (3):math:`1`: :math:`k_{T}=0.79(0.7^{0.02T}+0.40)` (:math:`k_{T} = 1/2` at :math:`200℃`):math:`2`: :math:`k_{T}=0.97(0.7^{0.029T}+0.22)` (:math:`k_{T} = 1/3` at :math:`200℃`):math:`3`: :math:`k_{T}=0.84(0.7^{0.0085T}+0.25)` (:math:`k_{T} = 2/3` at :math:`200℃`)
   ``unit`` |int|                                                       Tag to identify the unit from the list below. :math:`1`: :math:`N, m, sec, ℃`:math:`2`: :math:`kN, m, sec, ℃`:math:`3`: :math:`N, mm, sec, ℃`:math:`4`: :math:`kN, mm, sec, ℃`:math:`5`: :math:`lb, in, sec, ℃`:math:`6`: :math:`kip, in, sec, ℃`:math:`7`: :math:`lb, ft, sec, ℃`:math:`8`: :math:`kip, ft, sec, ℃`
   ==================================================================   ====================================================================================================================================================================================================================================================================================================================

.. admonition:: Recorders

        **Typical Element Recorders**

        Typical recorders for two-node element are available in the TripleFrictionPendulumX element.

              =================   ===================
              Recorder            Description
              =================   ===================
              globalForce         global forces
              localForce          local forces
              basicForce          basic forces
              basicDisplacement   basic displacements
              =================   ===================

        **TripleFrictionPendulumX Element Recorders**

        Subscript "i" of the response quantities in the following recorders refer to the numbering of the sliding interfaces, starting from bottom to top sliding interfaces. 

              ================   =============================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================
              Recorder           Description
              ================   =============================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================
              compDisplacement   Displacements (:math:`u_i`) and velocities (:math:`v_i`) at each sliding surface in the x and y directions :math:`(u_{2x}+u_{3x})/2`, :math:`u_{1x},u_{4x}`, :math:`(u_{2y}+u_{3y})/2`, :math:`u_{1y}`, :math:`u_{4y}`, :math:`(v_{2x}+v_{3x})/2`, :math:`v_{1x}`, :math:`v_{4x}`, :math:`(v_{2y}+v_{3y})/2`, :math:`v_{1y}`, :math:`v_{4y}` in accordance with Approach 1 (See Section 3 in [KimConstantinou2022]_. *Example: recorder Element<-file fileName> -time<-ele (ele1 ele2…)>compDisplacement*
              Parameters         Temperatures at surface (:math:`T_{2,3}`, :math:`T_1`, :math:`T_4`), Temperatures at depth :math:`t_1`, :math:`t_4` (:math:`T_{1, t1}`, :math:`T_{4, t4}`), coefficients of friction (:math:`\mu_{2,3}`, :math:`\mu_1`, :math:`\mu_4`), heat fluxes (:math:`HeatFlux_{2,3}`, :math:`HeatFlux_{1}`, :math:`HeatFlux_4`), pressure dependency factors (:math:`k_{p2,3}`, :math:`k_{p1}`, :math:`k_{p4}`), temperature dependency factors (:math:`k_{T2,3}`, :math:`k_{T1}`, :math:`k_{T4}`), and velocity dependency factors (:math:`k_{v2,3}`, :math:`k_{v1}`, :math:`k_{v4}`). *Example: recorder Element<-file fileName> -time<-ele (ele1 ele2…)>Parameters*
              ================   =============================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================================

Example
^^^^^^^

The example computes results for the triple friction pendulum isolator “Configuration A” described in [KimConstantinou2023]_ subjected to constant load and lateral motion of 600mm amplitude at 5sec period over 10 cycles.  A finite plate thickness of 20mm for both outer surfaces was specified.

.. figure:: /_static/TripleFrictionPendulumX/FIGURE4.jpg
   :align: center
   :figclass: align-center
   :width: 700

   **Figure 4. Force-displacement loop**

.. comment (figure FIGURE5.jpg omitted: file too large, see the official OpenSees documentation)
   :align: center
   :figclass: align-center
   :width: 700

   **Figure 5. Displacement histories at sliding surfaces**
   
.. comment (figure FIGURE6.jpg omitted: file too large, see the official OpenSees documentation)
   :align: center
   :figclass: align-center
   :width: 700

   **Figure 6. Temperature histories at sliding surfaces**

   
.. admonition:: Reference

   .. [DaoEtAl2013] Dao, N. D., Ryan, K. L., Sato, E. and Sasaki, T. (2013). “Predicting the displacement of triple pendulum bearings in a full-scale shaking experiment using a three-dimensional element”, Earthquake Engineering & Structural Dynamics, 42(11), 1677-1695. https://doi.org/10.1002/eqe.2293.

   .. [KimConstantinou2022] “Modeling triple friction pendulum bearings in program OpenSees including frictional heating effects”, Report No. MCEER-22-0001, Multidisciplinary Center for Earthquake Engineering Research, Buffalo, NY. 

   .. [KimConstantinou2023] “Modeling frictional heating effects in triple friction pendulum isolators”, Earthquake Engineering & Structural Dynamics, 52(4), 979–997. https://doi.org/10.1002/eqe.3797.

   .. [KimConstantinou2024] “Validity of models for frictional heating in sliding isolators”, Earthquake Engineering & Structural Dynamics, 53(3), 1308–1325. https://doi.org/10.1002/eqe.4067.

   .. [KumarEtAl2015] “Characterizing friction in sliding isolation bearings”, Earthquake Engineering & Structural Dynamics, 44(9), 1409-1425. https://doi.org/10.1002/eqe.2524.

Code Developed by: **Hyun-Myung Kim** and **Michael C. Constantinou**, University at Buffalo

For bug reporting, please contact: Hyun-Myung Kim (hkim59@buffalo.edu)
