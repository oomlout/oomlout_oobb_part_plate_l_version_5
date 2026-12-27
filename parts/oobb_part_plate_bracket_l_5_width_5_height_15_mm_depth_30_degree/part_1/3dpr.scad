$fn = 50;

difference() {
	union() {
		translate(v = [37.0, 0, 0]) {
			hull() {
				translate(v = [-32.0, 2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [32.0, 2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [-32.0, -2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [32.0, -2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
			}
		}
		translate(v = [40.04534467583259, 0, 17.629809471616706]) {
			rotate(a = [0, -30, 0]) {
				hull() {
					translate(v = [-28.25, 2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [28.25, 2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [-28.25, -2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [28.25, -2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
				}
			}
		}
	}
	union() {
		translate(v = [45.001, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [52.501, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [60.001, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [67.501, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [37.23176211353316, 0.0, 16.00480947161671]) {
			rotate(a = [0, -30, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [43.72695264191645, 0.0, 19.754809471616706]) {
			rotate(a = [0, -30, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [50.22214317029974, 0.0, 23.504809471616706]) {
			rotate(a = [0, -30, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [56.71733369868303, 0.0, 27.254809471616706]) {
			rotate(a = [0, -30, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [63.21252422706632, 0.0, 31.004809471616706]) {
			rotate(a = [0, -30, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
