// ============================================================================
// VLS-AGV — 2020 Aluminum Extrusion ESP32-S3-CAM Adjustable Line-Track Bracket
// Mounts onto the 2020 payload rail at selectable downward pitch angle (35 deg)
// ============================================================================

$fn = 48;

rail_w       = 20.0;
bracket_t    = 4.0;
arm_len      = 55.0;
cam_pitch    = 35.0;  // Downward tilt for floor red-marker detection
cam_w        = 32.0;
cam_h        = 42.0;
m5_hole      = 5.3;   // 2020 extrusion T-nut M5 bolt

module base_clamp() {
    difference() {
        cube([42, rail_w + 8, bracket_t]);
        translate([11, (rail_w + 8) / 2, -1]) cylinder(h = bracket_t + 2, d = m5_hole);
        translate([31, (rail_w + 8) / 2, -1]) cylinder(h = bracket_t + 2, d = m5_hole);
    }
}

module cam_plate() {
    difference() {
        cube([cam_w, bracket_t, cam_h]);
        // Camera lens clearance aperture
        translate([cam_w / 2, -1, cam_h * 0.55])
            rotate([-90, 0, 0]) cylinder(h = bracket_t + 2, d = 14.0);
        // 4x M2.5 mounting holes
        for (cx = [4, cam_w - 4], cz = [5, cam_h - 5]) {
            translate([cx, -1, cz]) rotate([-90, 0, 0]) cylinder(h = bracket_t + 2, d = 2.7);
        }
    }
}

base_clamp();
translate([5, rail_w + 4, 0]) cube([cam_w, bracket_t, arm_len]);
translate([5, rail_w + 4, arm_len]) rotate([cam_pitch, 0, 0]) cam_plate();
