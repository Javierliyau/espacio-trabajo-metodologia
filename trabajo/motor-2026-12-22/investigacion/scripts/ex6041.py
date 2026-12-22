from lib import *
U=units([("Probability models, conditioning and independence",1,3),("Counting",4,4),("Discrete random variables",5,7),("Continuous random variables",8,9),("Derived distributions, covariance, iterated expectation",10,12),("Bernoulli and Poisson processes",13,15),("Markov chains",16,18),("Limit theorems",19,20),("Bayesian inference",21,22),("Classical statistics",23,25)])
def Qs(s,fmt="m"):
    return Q(";".join(f"{a} {b} {fmt} {c}" for a,b,c in (x.split() for x in s.split(";"))))
A="U1:.5,U2:.5"
q1f10=Qs("1.1 10 U3;1.2 10 U3;1.3 10 U3;1.4 10 "+A+";1.5 5 U3;1.6 10 U1;1.7 10 U3;1.8 10 U1:.5,U3:.5;2.1 10 U1;2.2 10 U1;2.3 10 U3")
q1f09=Qs("B1 10 U1;B2a 10 U3;B2bi 12 U1;B2bii 12 U1;B2c 10 U2;B3a 10 U3;B3b 12 U3;B3c 12 U3;B3di 5 U3;B3dii 5 U3")
q1s09=Qs("1a 4 U1;1b 4 U1;1c 4 U1;1d 4 U1;1e 4 U2;1f 4 U3;1g 4 U3;1h 4 U3;1i 4 U3;1j 4 U3","a")+Qs("2a - U1;2b - U1;2c - U2:.5,U1:.5;2d - U2:.5,U1:.5;2e - U3;2f - U3;3a - U3;3b - U3;3c - U3;3d - U1;3e - U1;3f - U3;3g - U3;3h - U3")
q2f10=Qs("1.1 10 U4;1.2 10 U4;1.3 10 U4;1.4 10 U5;1.5 10 U4:.5,U5:.5;1.6 10 U5;1.7 10 U5;1.8 10 U4;2.1 10 U4;2.2 10 U5;2.3 5 U5;2.4 5 U5")
q2f09=Qs("2a 7 U4;2b 7 U4;2c 7 U4;2d 7 U4;2e 7 U4;2f 7 U5")+Qs("3a 5 U5;3b 5 U5","a")+Qs("4ai 5 U5;4aii 5 U5;4b 7 U5;4c 8 U4;5a 7 U5;5b 7 U5;5c 7 U5")
q2s08=Qs("1a 4 U4;1b 4 U4;1c 4 U5;1d 4 U4;1e 4 U5;1f 4 U6;1g 4 U5;1h 4 U8;1i 4 U4","a")+Qs("2a 4 U4:.5,U6:.5;2b 5 U4:.5,U6:.5;2c 5 U4;2d 8 U5;2e 5 U4;2f 6 U8;3a 4 U5;3b 6 U5;3c 6 U9:.5,U4:.5;3d 6 U5;3e 6 U5")
ff10=Qs("1.1 4 U7;1.2 4 U7;1.3 4 U7;1.4 4 U7;1.5 4 U7;1.6 4 U7;1.7 4 U7:.5,U8:.5;1.8 4 U7:.5,U8:.5;2.1 3 U6;2.2a 3 U6;2.2b 3 U6;2.2c 3 U6;2.3a 3 U6;2.3b 3 U6;2.4a 5 U6;2.4b 5 U6;2.4c 5 U6;2.4d 5 U6;2.5 5 U8;2.6 5 U10;2.7 5 U8;2.8 5 U10;2.9a 5 U5;2.9b 5 U9")
ff09=Qs("2a 5 U4;2b 5 U4;2c 5 U4;2d 5 U5;3a 5 U7;3b 5 U7;3c 5 U7;3d 5 U7;3e 5 U7;4a 5 U6;4b 5 U6:.5,U5:.5;4c 5 U8;4d 5 U6;4e 5 U6;4f 5 U6;5a 5 U5;5b 5 U5;5c 5 U9;5d 5 U9;5e 5 U9")
fs09=Qs("1a 6 U8;1b 6 U8;1c 6 U8","v")+Qs("2a 4 U6;2b 4 U7;2c 4 U7;2d 4 U4;2e 4 U10;2f 4 U10","a")+Qs("3a 4 U6;3b 4 U6;3c 4 U6;4a 6 U8;4b 6 U8;4c 6 U8;5a 6 U10;5b 6 U10;6a 4 U7;6b 4 U7;6c 4 U7;6d 5 U7;6e 5 U7;7a 6 U8;7b 6 U8")
