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
		translate(v = [-11.136931803688123, 11.136931803688125, 0]) {
			rotate(a = [0, 0, 135]) {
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
	}
}
