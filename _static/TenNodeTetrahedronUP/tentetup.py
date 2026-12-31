import openseespy.opensees as ops

ops.model('basic', '-ndm', 3, '-ndf', 4)
ops.node(1, 0.0, 0.0, 0.0)
ops.node(2, 1.0, 0.0, 0.0)
ops.node(3, 0.0, 1.0, 0.0)
ops.node(4, 0.0, 0.0, 1.0)
for i in (1, 2, 3):
    ops.fix(i, 1, 1, 1, 0)                   # fixed and undrained
ops.fix(4, 0, 0, 0, 1)                       # free and drained

# midside nodes, without pore pressure
ops.model('basic', '-ndm', 3, '-ndf', 3)
edges = ((1, 2), (2, 3), (3, 1), (1, 4), (3, 4), (2, 4))
for i, (a, b) in enumerate(edges):
    ops.node(i + 5, *(0.5*(p + q) for p, q in zip(ops.nodeCoord(a), ops.nodeCoord(b))))
for i in (5, 6, 7):
    ops.fix(i, 1, 1, 1)

Kf, n = 24000.0, 0.375                       # bulk modulus of the fluid, porosity
ops.nDMaterial('ElasticIsotropic', 1, 12000.0, 0.25, 2.0)
ops.element('TenNodeTetrahedronUP', 1, *range(1, 11), 1, Kf/n, 1.0, 1.0e-6, 1.0e-6, 1.0e-6, 0.0, 0.0, -9.81)

ops.constraints('Transformation')
ops.numberer('RCM')
ops.system('FullGeneral')
ops.test('NormDispIncr', 1.0e-8, 20)
ops.algorithm('Newton')
ops.integrator('Newmark', 0.6, 0.3025)
ops.analysis('Transient')
ok = ops.analyze(20, 0.01)
print('completed:', ok == 0)
print('pore pressure', [round(ops.nodeVel(i, 4), 3) for i in range(1, 5)])
print(f"settlement of the top {-ops.nodeDisp(4, 3):.3e}")
