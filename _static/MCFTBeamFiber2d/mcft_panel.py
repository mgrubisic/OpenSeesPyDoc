"""Panel PV20 of Vecchio and Collins (1986) in pure shear: complete MCFT with nDMaterial MCFTBeamFiber2d.

One fiber of unit area carries the shear stress, the axial force is zero. Units: N, mm, MPa.

Code Developed by: Marin Grubišić (University of Osijek, GRIT Engineering, Osijek, Croatia; marin.grubisic@gfos.hr).
"""
import math

import openseespy.opensees as ops

fc, epsc0, Es = 19.6, 0.0018, 2.0e5
rhox, fyx, rhoy, fyy = 0.0179, 460.0, 0.0089, 297.0
sx, sy, agg = 47.0, 44.0, 6.0             # crack spacings and aggregate size


def panel(gamma=0.0095, steps=1000):
    """Shear strain and shear stress of the panel, and the state of the fiber."""
    vc = 0.18*math.sqrt(fc)/0.31
    ax, ay = (24.0*s/(0.31*(agg + 16.0)) for s in (sx, sy))
    ops.wipe()
    ops.model('basic', '-ndm', 2, '-ndf', 3)
    ops.node(1, 0.0, 0.0)
    ops.node(2, 0.0, 0.0)
    ops.fix(1, 1, 1, 1)
    ops.fix(2, 0, 0, 1)
    ops.nDMaterial('MCFTBeamFiber2d', 1, fc, epsc0, 2.0*fc/epsc0, 0.33*math.sqrt(fc), rhoy, Es, fyy, 1e-4,
                   '-rhox', rhox, Es, fyx, 1e-4, '-softening', 1, '-epsft', 1e-6,
                   '-tensionStiffening', 200.0, '-crackCheck', vc, ax, ay, 2)
    ops.section('NDFiber', 1)
    ops.fiber(0.0, 0.0, 1.0, 1)
    ops.element('zeroLengthSection', 1, 1, 2, 1)
    ops.timeSeries('Linear', 1)
    ops.pattern('Plain', 1, 1)
    ops.sp(2, 2, 1.0)                     # shear strain = pseudo-time
    ops.constraints('Transformation')
    ops.numberer('Plain')
    ops.system('FullGeneral')
    ops.test('NormUnbalance', 1e-8, 50)
    ops.algorithm('NewtonLineSearch')
    ops.integrator('LoadControl', gamma/steps)
    ops.analysis('Static')
    g, v, state = [0.0], [0.0], []
    for _ in range(steps):
        if ops.analyze(1) != 0:
            break
        g.append(ops.getTime())
        v.append(ops.eleResponse(1, 'section', 'force')[2])
        state.append(ops.eleResponse(1, 'section', 'fiber', 0, 'state'))
    return g, v, state


if __name__ == '__main__':
    g, v, state = panel()
    first = next(i for i, s in enumerate(state) if s[9] >= fyy)
    print(f"strength {max(v):.2f} MPa (Vecchio and Collins: calculated 4.55 MPa, test 4.26 MPa)")
    print(f"transverse steel yields at {v[first + 1]:.2f} MPa, shear strain {1e3*g[first + 1]:.2f}e-3")
