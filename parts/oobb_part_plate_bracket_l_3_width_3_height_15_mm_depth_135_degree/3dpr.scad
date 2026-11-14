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
		translate(v = [-0.1013978977553851, 0, 25.7079996155536]) {
			rotate(a = [0, -135, 0]) {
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
		translate(v = [22.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [30.0, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 1.8);
		}
		translate(v = [37.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [2.196699141100895, 0.0, 23.40990257669732]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-3.1066017177982115, 0.0, 28.713203435596427]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-8.409902576697316, 0.0, 34.01650429449553]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
