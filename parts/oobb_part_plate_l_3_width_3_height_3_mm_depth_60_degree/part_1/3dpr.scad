$fn = 50;

difference() {
	union() {
		translate(v = [15.0, 0, 0]) {
			hull() {
				translate(v = [-17.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [17.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [-17.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [17.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
			}
		}
		translate(v = [7.875000000000002, 13.639900109604907, 0]) {
			rotate(a = [0, 0, 60]) {
				hull() {
					translate(v = [-15.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [15.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [-15.75, -2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [15.75, -2.5, 0]) {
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
		translate(v = [7.500000000000002, 12.990381056766578, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [11.250000000000002, 19.48557158514987, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [15.000000000000004, 25.980762113533157, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
