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
		translate(v = [25.7079996155536, 0, 15.101397897755387]) {
			rotate(a = [0, -45, 0]) {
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
		translate(v = [37.5, 0.0, -7.5]) {
			cylinder(h = 30.0, r = 3.25);
		}
		translate(v = [28.713203435596427, 0.0, 18.106601717798213]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [34.01650429449553, 0.0, 23.40990257669732]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
