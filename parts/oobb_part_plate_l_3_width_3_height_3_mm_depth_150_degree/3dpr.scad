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
		translate(v = [-13.639900109604909, 7.874999999999999, 0]) {
			rotate(a = [0, 0, 150]) {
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
		translate(v = [-12.99038105676658, 7.499999999999999, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-19.48557158514987, 11.249999999999998, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-25.98076211353316, 14.999999999999998, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
