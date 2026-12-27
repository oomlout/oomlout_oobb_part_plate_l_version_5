$fn = 50;

difference() {
	union() {
		translate(v = [30.0, 0, 0]) {
			hull() {
				translate(v = [-32.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [32.0, 2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [-32.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
				translate(v = [32.0, -2.5, 0]) {
					cylinder(h = 3, r = 5);
				}
			}
		}
		translate(v = [-26.63028116637149, 15.374999999999998, 0]) {
			rotate(a = [0, 0, 150]) {
				hull() {
					translate(v = [-30.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [30.75, 2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [-30.75, -2.5, 0]) {
						cylinder(h = 3, r = 5);
					}
					translate(v = [30.75, -2.5, 0]) {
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
		translate(v = [37.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [45.0, 0.0, 0.0]) {
			cylinder(h = 3, r = 3.25);
		}
		translate(v = [52.5, 0.0, 0.0]) {
			cylinder(h = 3, r = 1.8);
		}
		translate(v = [60.0, 0.0, 0.0]) {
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
		translate(v = [-32.47595264191645, 18.749999999999996, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-38.97114317029974, 22.499999999999996, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-45.46633369868303, 26.249999999999996, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-51.96152422706632, 29.999999999999996, 0.0]) {
			rotate(a = [0, 0, 150]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
