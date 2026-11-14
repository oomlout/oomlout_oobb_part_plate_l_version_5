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
		translate(v = [-15.374999999999993, 26.63028116637149, 0]) {
			rotate(a = [0, 0, 120]) {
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
		translate(v = [-7.4999999999999964, 12.99038105676658, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-11.249999999999995, 19.48557158514987, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-14.999999999999993, 25.98076211353316, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-18.749999999999993, 32.47595264191645, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-22.49999999999999, 38.97114317029974, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [-26.24999999999999, 45.46633369868303, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [-29.999999999999986, 51.96152422706632, 0.0]) {
			rotate(a = [0, 0, 120]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
