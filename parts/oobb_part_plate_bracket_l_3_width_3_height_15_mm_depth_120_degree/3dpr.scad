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
		translate(v = [4.870190528383294, 0, 27.054963619066008]) {
			rotate(a = [0, -120, 0]) {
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
		translate(v = [6.496190528383294, 0.0, 24.24038105676658]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [2.7461905283832952, 0.0, 30.73557158514987]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-1.003809471616703, 0.0, 37.23076211353316]) {
			rotate(a = [0, -120, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
