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
		translate(v = [15, 0, 22.0]) {
			rotate(a = [0, -90, 0]) {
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
		translate(v = [15.0, 0.0, 22.5]) {
			rotate(a = [0, -90, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [15.0, 0.0, 30.0]) {
			rotate(a = [0, -90, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [15.0, 0.0, 37.5]) {
			rotate(a = [0, -90, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
	}
}
