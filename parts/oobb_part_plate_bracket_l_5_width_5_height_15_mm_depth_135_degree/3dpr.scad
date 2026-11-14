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
		translate(v = [-10.707999615553597, 0, 36.31460133335181]) {
			rotate(a = [0, -135, 0]) {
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
		translate(v = [-13.713203435596423, 0.0, 39.31980515339464]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-19.01650429449553, 0.0, 44.623106012293746]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [-24.319805153394633, 0.0, 49.92640687119285]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [-29.62310601229374, 0.0, 55.22970773009196]) {
			rotate(a = [0, -135, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
