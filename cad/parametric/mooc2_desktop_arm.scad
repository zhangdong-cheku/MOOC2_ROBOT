// ============================================================================
// MOOC2_ROBOT — Parametric 5-DOF Desktop Embodied Robotic Arm (AISCAD Ready)
// Tune link lengths & joint pose angles directly; open in AISCAD for .scadz sim
// ============================================================================

$fn = 48;

// Link geometry (mm) — synced with software/mooc2_arm_sdk.py
d1_base   = 95.0;
l2_upper  = 145.0;
l3_fore   = 135.0;
l4_wrist  = 55.0;

// Preview joint angles (deg)
q1 = 15;
q2 = 25;
q3 = 40;
q5 = 20;

module joint_drum(d = 54, h = 42) {
    color([0.18, 0.22, 0.28]) cylinder(h = h, d = d, center = true);
}

module link_bar(len, w = 32, t = 22) {
    color([0.88, 0.90, 0.94]) translate([-w / 2, -t / 2, 0]) cube([w, t, len]);
}

// Pedestal base
color([0.15, 0.42, 0.75]) cylinder(h = 28, d = 130);
translate([0, 0, 28]) cylinder(h = d1_base - 28, d = 68);

// Kinematic chain
translate([0, 0, d1_base])
rotate([0, 0, q1]) {
    rotate([90, 0, 0]) joint_drum(58, 48);
    rotate([0, q2, 0]) {
        link_bar(l2_upper, 34, 24);
        translate([0, 0, l2_upper]) {
            rotate([90, 0, 0]) joint_drum(50, 42);
            rotate([0, q3, 0]) {
                link_bar(l3_fore, 28, 20);
                translate([0, 0, l3_fore]) {
                    rotate([90, 0, 0]) joint_drum(40, 34);
                    rotate([0, q5, 0]) {
                        link_bar(l4_wrist, 22, 18);
                        color([0.95, 0.62, 0.08])
                            translate([0, 0, l4_wrist]) cylinder(h = 8, d = 44);
                    }
                }
            }
        }
    }
}
