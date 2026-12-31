import math

import openseespy.opensees as ops

ops.model('basic', '-ndm', 2, '-ndf', 3)
for i in range(3):
    ops.node(i + 1, 0.0, 3.0*i)
ops.fix(1, 1, 1, 1)
for i in (2, 3):
    ops.mass(i, 1000.0, 1000.0, 0.0)
ops.geomTransf('Linear', 1)
for i in (1, 2):
    ops.element('elasticBeamColumn', i, i, i + 1, 0.09, 3.0e10, 6.75e-4, 1)

# vertical load, kept during the modal analysis
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)
ops.load(3, 500.0, -2.0e4, 0.0)
ops.constraints('Transformation')
ops.numberer('RCM')
ops.system('BandGeneral')
ops.integrator('LoadControl', 1.0)
ops.algorithm('Linear')
ops.analysis('Static')
ops.analyze(1)
M_static = ops.eleResponse(1, 'force')[2]

ops.eigen('-fullGenLapack', 2)
modal = ops.modalProperties('-return')
Sa = 5.0                                     # constant spectral acceleration
M = []
for i in (1, 2):
    r = ops.modalResponse(i, '-ele', 1, 'force')[2]      # moment at the base for the mode shape
    M.append(r*modal['partiFactorMX'][i - 1]*Sa/modal['eigenLambda'][i - 1])

print(f"static moment {M_static:.1f} Nm, after modalResponse {ops.eleResponse(1, 'force')[2]:.1f} Nm")
print(f"modal moments {abs(M[0]):.1f} and {abs(M[1]):.1f} Nm, SRSS {math.hypot(*M):.1f} Nm")
