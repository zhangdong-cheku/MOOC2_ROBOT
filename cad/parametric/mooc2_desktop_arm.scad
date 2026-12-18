// ============================================================================
// MOOC2_ROBOT — Printable STS3215 5-DOF Desktop Arm + Ø44mm Quick-Swap Flange Kit (v1.3.0)
// Parts on build plate:
//   1. Counterweight ballast base (Ø124 mm, M4 desk clamp slots + 6704 bearing race)
//   2. STS3215 servo pocket U-bracket (45.2 x 24.8 mm pocket + F688 back-pivot bore)
//   3. Ribbed upper-arm link (145 mm pitch-to-pitch) & forearm link (135 mm)
//   4. Standardized Ø44 mm 4xM3 (PCD 32 mm) quick-swap wrist tool flange
// Open in AISCAD (https://github.com/zhangdong-cheku/AISCAD) to customize or print individually!
// ============================================================================

$fn = 64;

upper_arm_pitch = 145.0;
forearm_pitch   = 135.0;
flange_od       = 44.0;
flange_pcd      = 32.0;
sts_w           = 24.9;
sts_l           = 45.4;

module ballast_base() {
    difference() {
        union() {
            cylinder(h = 10, d = 124);
            cylinder(h = 34, d = 76);
        }
        // Bottom counterweight steel-shot / M8 nut ballast pocket
        translate([0, 0, -1]) cylinder(h = 18, d = 58);
        // STS3215 J1 vertical pocket
        translate([0, 0, 24]) cube([sts_w, sts_l, 24], center = true);
        // 4x M4 desk-clamp slots
        for (a = [0 : 90 : 270])
            rotate([0, 0, a]) translate([52, 0, -1]) cylinder(h = 14, d = 4.5);
    }
}

module sts3215_u_bracket(span = 56) {
    difference() {
        union() {
            cube([38, 34, 5], center = true);
            for (sy = [-1, 1])
                translate([0, sy * 15.5, span / 2]) cube([38, 4, span], center = true);
        }
        cylinder(h = 14, d = 6.2, center = true);
        for (sy = [-1, 1])
            translate([0, sy * 15.5, span - 12]) rotate([90, 0, 0]) cylinder(h = 12, d = 8.1, center = true);
    }
}

module ribbed_link(pitch = 145) {
    difference() {
        union() {
            cylinder(h = 8, d = 32);
            translate([pitch, 0, 0]) cylinder(h = 8, d = 30);
            hull() {
                translate([12, 0, 4]) cube([4, 24, 8], center = true);
                translate([pitch - 12, 0, 4]) cube([4, 22, 8], center = true);
            }
        }
        translate([0, 0, -1]) cylinder(h = 12, d = 6.2);
        translate([pitch, 0, -1]) cylinder(h = 12, d = 6.2);
        // Weight-reduction truss pockets
        for (k = [1 : 3])
            translate([pitch * k / 4, 0, 4]) cube([pitch / 6, 12, 12], center = true);
    }
}

module quick_swap_flange_44mm() {
    difference() {
        union() {
            cylinder(h = 6, d = flange_od);
            translate([0, 0, 6]) cylinder(h = 4, d = 22); // Alignment boss
        }
        translate([0, 0, -1]) cylinder(h = 14, d = 6.2);  // Center cable/vacuum pass-through
        for (a = [0 : 90 : 270])
            rotate([0, 0, a]) translate([flange_pcd / 2, 0, -1]) cylinder(h = 12, d = 3.2);
    }
}

translate([-85, 0, 0]) ballast_base();
translate([10, -55, 2.5]) sts3215_u_bracket(56);
translate([0, -10, 0]) ribbed_link(upper_arm_pitch);
translate([0, 32, 0]) ribbed_link(forearm_pitch);
translate([-85, 85, 0]) quick_swap_flange_44mm();
