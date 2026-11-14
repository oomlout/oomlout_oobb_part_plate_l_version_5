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
		translate(v = [-17.545344675832588, 0, 30.620190528383286]) {
			rotate(a = [0, -150, 0]) {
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
		translate(v = [-1.74038105676658, 0.0, 21.49519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-8.23557158514987, 0.0, 25.24519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-14.73076211353316, 0.0, 28.99519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-21.22595264191645, 0.0, 32.74519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-27.72114317029974, 0.0, 36.49519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-34.21633369868303, 0.0, 40.24519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-40.71152422706632, 0.0, 43.99519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
