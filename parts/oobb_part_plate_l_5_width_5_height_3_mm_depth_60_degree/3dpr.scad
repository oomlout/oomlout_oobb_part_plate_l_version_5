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
		translate(v = [15.375000000000004, 26.630281166371486, 0]) {
			rotate(a = [0, 0, 60]) {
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
		translate(v = [7.500000000000002, 12.990381056766578, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [11.250000000000002, 19.48557158514987, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [15.000000000000004, 25.980762113533157, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [18.750000000000004, 32.47595264191645, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [22.500000000000004, 38.97114317029974, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
		translate(v = [26.250000000000007, 45.46633369868302, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 1.8);
			}
		}
		translate(v = [30.000000000000007, 51.96152422706631, 0.0]) {
			rotate(a = [0, 0, 60]) {
				cylinder(h = 3, r = 3.25);
			}
		}
	}
}
