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
		translate(v = [-2.629809471616703, 0, 40.04534467583259]) {
			rotate(a = [0, -120, 0]) {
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
		translate(v = [22.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [30.0, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [37.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [45.0, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [52.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [60.0, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [67.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [6.495190528383294, 0.0, 24.24038105676658]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [2.7451905283832954, 0.0, 30.73557158514987]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-1.0048094716167029, 0.0, 37.23076211353316]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-4.754809471616703, 0.0, 43.72595264191645]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-8.5048094716167, 0.0, 50.22114317029974]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-12.2548094716167, 0.0, 56.71633369868303]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-16.004809471616696, 0.0, 63.21152422706632]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
