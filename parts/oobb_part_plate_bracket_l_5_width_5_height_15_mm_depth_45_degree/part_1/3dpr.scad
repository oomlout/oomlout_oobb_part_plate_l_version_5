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
		translate(v = [36.31460133335182, 0, 25.7079996155536]) {
			rotate(a = [0, -45, 0]) {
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
		translate(v = [39.31980515339464, 0.0, 28.713203435596427]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [44.623106012293746, 0.0, 34.01650429449553]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
		translate(v = [49.92640687119285, 0.0, 39.31980515339464]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 3.25);
			}
		}
		translate(v = [55.22970773009196, 0.0, 44.623106012293746]) {
			rotate(a = [0, -45, 0]) {
				cylinder(h = 22.5, r = 1.8);
			}
		}
	}
}
