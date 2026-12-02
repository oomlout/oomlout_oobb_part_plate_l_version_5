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
		translate(v = [-4.554963619066006, 0, 23.12019052838329]) {
			rotate(a = [0, -150, 0]) {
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
		translate(v = [22.501, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [30.001, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [37.501, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [-1.7393810567665802, 0.0, 21.49519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-8.23457158514987, 0.0, 25.24519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-14.72976211353316, 0.0, 28.99519052838329]) {
			rotate(a = [0, -150, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
