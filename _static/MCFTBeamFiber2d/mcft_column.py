"""Pushover of a short reinforced concrete column with nDMaterial MCFTBeamFiber2d.

The column is fixed at both ends (no rotation at the top) and carries a constant axial force.
Two stirrup spacings are compared, with and without dowel action of the bars. Units: N, mm, MPa.

Code Developed by: Marin Grubišić (University of Osijek, GRIT Engineering, Osijek, Croatia; marin.grubisic@gfos.hr).
"""
import math

import openseespy.opensees as ops
from openseespy.solvers import analyze_displacement_control, analyze_load_control

# geometry and mean material strengths
b, h, H = 350.0, 350.0, 1200.0            # width, depth, clear height
N = 400.0e3                               # axial compression
fc, epsc0, agg = 35.0, 0.0022, 16.0       # concrete, largest aggregate size
Es, fy, fyw = 2.0e5, 520.0, 520.0         # longitudinal bars and stirrups
db, dw = 20.0, 8.0                        # bar diameters
layers = ((-125.0, 4), (0.0, 2), (125.0, 4))   # position and number of the bars
nel = 8                                   # elements over the height
Le = H/nel


def concrete(spacing):
    """Arguments of the concrete and options shared by all fibers."""
    Ec, ft = 2.0*fc/epsc0, 0.33*math.sqrt(fc)
    rhoy = 2.0*math.pi*dw**2/4.0/(b*spacing)
    epscu = epsc0 + 2.0*8.8*math.sqrt(fc)/(1.1*fc*Le)      # crushing energy 8.8*sqrt(fc) N/mm, residual 0.1*fc
    epsft = 73.0e-3*fc**0.18/(ft*0.9*h)                    # fracture energy 0.073*fc**0.18 N/mm, inclined crack
    vc = 0.18*math.sqrt(fc)/0.31                           # crack check: spacing of bars and stirrups
    ax, ay = (24.0*s/(0.31*(agg + 16.0)) for s in (125.0, min(spacing, 0.9*h)))
    rhox = sum(n for _, n in layers)*math.pi*db**2/4.0/(b*h)
    args = (fc, epsc0, Ec, ft, rhoy, Es, fyw, 0.005, '-epscu', epscu, '-epsft', epsft,
            '-softening', 2, '-tensionStiffening', 500.0, '-crackCheck', vc, ax, ay, 2)
    return args, ('-crackBars', rhox, Es, fy)


def dowel(area, n):
    """Dowel action of n bars that push into the core, as stress over the area of the bars."""
    kf = 127.0*0.8*math.sqrt(fc)/db**(2.0/3.0)             # foundation modulus, He and Kwan (2001)
    I = math.pi*db**4/64.0
    lam = (kf*db/(4.0*Es*I))**0.25
    return ('-dowel', n*Es*I*lam**3*Le/area, n*1.27*db**2*math.sqrt(fc*fy)/area)


def pushover(spacing, with_dowel, target=24.0):
    ops.wipe()
    ops.model('basic', '-ndm', 2, '-ndf', 3)
    for i in range(nel + 1):
        ops.node(i + 1, 0.0, i*Le)
    ops.fix(1, 1, 1, 1)
    ops.fix(nel + 1, 0, 0, 1)

    args, crossing = concrete(spacing)
    ops.nDMaterial('MCFTBeamFiber2d', 1, *args, *crossing)              # concrete between the bar layers
    ops.section('NDFiber', 1)
    ops.patch('rect', 1, 20, 1, -h/2, -b/2, h/2, b/2)
    for k, (y, n) in enumerate(layers):
        # a bar layer as its own fiber: rhox = 1 and negligible concrete and stirrups
        area = n*math.pi*db**2/4.0
        # the layer on the side towards which the column moves pushes its cover: no dowel action (conservative)
        pushes_core = k != 0
        bars = ('-rhox', 1.0, Es, fy, 0.01)
        if with_dowel and pushes_core:
            bars += dowel(area, n) + ('-barInteraction',)
        ops.nDMaterial('MCFTBeamFiber2d', 10 + k, 1.0e-3, 0.002, 1.0, 1.0e-4, 0.0, Es, fy, 0.0, *bars)
        ops.fiber(y, 0.0, area, 10 + k)

    ops.beamIntegration('Legendre', 1, 1, 1)                            # one point: no shear locking
    ops.geomTransf('PDelta', 1)
    for i in range(nel):
        ops.element('timoshenkoBeamColumn', i + 1, i + 1, i + 2, 1, 1)

    ops.timeSeries('Linear', 1)
    ops.pattern('Plain', 1, 1)
    ops.load(nel + 1, 0.0, -N, 0.0)
    ops.constraints('Transformation')
    ops.numberer('RCM')
    ops.system('BandGeneral')
    ops.integrator('LoadControl', 0.1)
    ops.test('NormDispIncr', 1.0e-6, 25)
    ops.algorithm('Newton')
    ops.analysis('Static')
    options = dict(preset='stko', test=('NormDispIncr', 1.0e-6, 25), verbose=False)
    analyze_load_control(initial_num_incr=10, **options)
    ops.loadConst('-time', 0.0)

    ops.timeSeries('Linear', 2)
    ops.pattern('Plain', 2, 2)
    ops.load(nel + 1, 1.0, 0.0, 0.0)
    u, V, state = [0.0], [0.0], []

    def record(_):
        u.append(ops.nodeDisp(nel + 1, 1))
        V.append(ops.getTime()/1.0e3)
        # fiber at the axis of the element with the largest shear strain
        s = max((ops.eleResponse(e + 1, 'section', 'fiber', 0.0, 0.0, 1, 'state') for e in range(nel)), key=lambda q: abs(q[2]))
        state.append((s[9], s[12], s[2]*Le))          # stirrup stress, softening factor, slip
        return 0

    res = analyze_displacement_control(control_node=nel + 1, control_dof=1, target_disps=[0.0, target],
                                       trial_disp_incr=0.05, on_after_step=[record], **options)
    return u, V, state, res.converged


if __name__ == '__main__':
    for spacing in (250.0, 100.0):
        for with_dowel in (False, True):
            u, V, state, ok = pushover(spacing, with_dowel)
            i = max(range(len(V)), key=V.__getitem__)
            print(f"stirrups at {spacing:3.0f} mm, dowel {str(with_dowel):5}: peak {V[i]:5.1f} kN at {u[i]:4.1f} mm, "
                  f"at {u[-1]:4.1f} mm {V[-1]:5.1f} kN; at the peak: stirrup stress {state[i-1][0]:5.0f} MPa, "
                  f"softening factor {state[i-1][1]:.2f}, slip {state[i-1][2]:.2f} mm; completed: {ok}")
