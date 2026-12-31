# Panel PV20 of Vecchio and Collins (1986) in pure shear, one fiber of MCFTBeamFiber2d. Units: N, mm.
# The same model as mcft_panel.py. Run with: OpenSees mcft_panel.tcl
# Code Developed by: Marin Grubisic (University of Osijek, GRIT Engineering, Osijek, Croatia; marin.grubisic@gfos.hr).

set fc 19.6;     set epsc0 0.0018;  set Es 2.0e5
set rhox 0.0179; set fyx 460.0;     set rhoy 0.0089;  set fyy 297.0
set sx 47.0;     set sy 44.0;       set agg 6.0;      # crack spacings and aggregate size
set gamma 0.0095; set steps 1000

set vc [expr 0.18*sqrt($fc)/0.31]
set ax [expr 24.0*$sx/(0.31*($agg + 16.0))]
set ay [expr 24.0*$sy/(0.31*($agg + 16.0))]

model basic -ndm 2 -ndf 3
node 1 0.0 0.0
node 2 0.0 0.0
fix 1 1 1 1
uniaxialMaterial Elastic 9 1.0
element zeroLength 2 1 2 -mat 9 -dir 6;    # keeps one free degree of freedom
nDMaterial MCFTBeamFiber2d 1 $fc $epsc0 [expr 2.0*$fc/$epsc0] [expr 0.33*sqrt($fc)] $rhoy $Es $fyy 1.0e-4 \
    -rhox $rhox $Es $fyx 1.0e-4 -softening 1 -epsft 1.0e-6 \
    -tensionStiffening 200.0 -crackCheck $vc $ax $ay 2
section NDFiber 1 { fiber 0.0 0.0 1.0 1 }
element zeroLengthSection 1 1 2 1
timeSeries Linear 1
pattern Plain 1 1 { sp 2 2 1.0 };          # shear strain = pseudo-time
constraints Transformation
numberer Plain
system FullGeneral
test NormUnbalance 1.0e-8 50
algorithm NewtonLineSearch
integrator LoadControl [expr $gamma/$steps]
analysis Static

set strength 0.0
set first 0
for {set i 0} {$i < $steps} {incr i} {
    if {[analyze 1] != 0} { break }
    set v [lindex [eleResponse 1 section force] 2]
    set state [eleResponse 1 section fiber 0.0 0.0 1 state]
    if {$v > $strength} { set strength $v }
    if {!$first && [lindex $state 9] >= $fyy} {
        set first 1
        puts [format "transverse steel yields at %.2f MPa, shear strain %.2e" $v [getTime]]
    }
}
puts [format "strength %.2f MPa" $strength]
