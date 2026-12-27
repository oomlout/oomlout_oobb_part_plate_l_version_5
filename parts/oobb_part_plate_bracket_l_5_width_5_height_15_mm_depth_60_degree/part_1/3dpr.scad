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
		translate(v = [30.620190528383294, 0, 32.54534467583258]) {
			rotate(a = [0, -60, 0]) {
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
		translate(v = [30.001, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [37.501, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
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
		translate(v = [21.49619052838329, 0.0, 16.740381056766577]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [25.24619052838329, 0.0, 23.23557158514987]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [28.996190528383295, 0.0, 29.730762113533157]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [32.74619052838329, 0.0, 36.22595264191645]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [36.49619052838329, 0.0, 42.72114317029974]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [40.246190528383295, 0.0, 49.21633369868302]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [43.996190528383295, 0.0, 55.71152422706631]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
