$fn = 50;

difference() {
	union() {
		translate(v = [22.0, 0, 0]) {
			hull() {
				translate(v = [-17.0, 2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [17.0, 2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [-17.0, -2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
				translate(v = [17.0, -2.5, 0]) {
					cylinder(h = 15, r = 5);
				}
			}
		}
		translate(v = [23.12019052838329, 0, 19.554963619066005]) {
			rotate(a = [0, -60, 0]) {
				hull() {
					translate(v = [-13.25, 2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [13.25, 2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [-13.25, -2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
					translate(v = [13.25, -2.5, 0]) {
						cylinder(h = 15, r = 5);
					}
				}
			}
		}
	}
	union() {
		translate(v = [30.0, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [37.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [21.49519052838329, 0.0, 16.740381056766577]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [25.24519052838329, 0.0, 23.23557158514987]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [28.995190528383294, 0.0, 29.730762113533157]) {
			rotate(a = [0, -60, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
