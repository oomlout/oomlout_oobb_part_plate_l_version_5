$fn = 50;

difference() {
	union() {
		translate(v = [30.0, 0, 0]) {
			hull() {
				translate(v = [-32.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [32.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [-32.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [32.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
			}
		}
		translate(v = [-21.743533521486334, 21.743533521486338, 0]) {
			rotate(a = [0, 0, 135]) {
				hull() {
					translate(v = [-30.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [30.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [-30.75, -2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [30.75, -2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
				}
			}
		}
	}
	union() {
		cylinder(h = 3, r = 3.25);
		translate(v = [7.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [15.0, 0.0, 0.0]) {
			cylinder(h = 3, r = 3.25);
		}
		translate(v = [22.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [30.0, 0.0, 0.0]) {
			cylinder(h = 3, r = 3.25);
		}
		translate(v = [37.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [45.0, 0.0, 0.0]) {
			cylinder(h = 3, r = 3.25);
		}
		translate(v = [52.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [60.0, 0.0, 0.0]) {
			cylinder(h = 3, r = 3.25);
		}
		translate(v = [-10.606601717798211, 10.606601717798213, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-15.909902576697318, 15.90990257669732, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-21.213203435596423, 21.213203435596427, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-26.51650429449553, 26.516504294495533, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-31.819805153394636, 31.81980515339464, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-37.12310601229374, 37.123106012293746, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-42.426406871192846, 42.42640687119285, 0.0]) {
			rotate(a = [0, 0, 135]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
