"""Independent Fourier, null-space and close-grid interpolation checks."""
from math import comb, factorial
import numpy as np
a,h,v,theta=1.3,.35,.2,.23
j=np.arange(1,5.)
x=np.linspace(0,2*np.pi,32,endpoint=False)
def image(d,w):
    return sum(a*np.exp(-h*k-w*k*k/2)*np.cos(k*d)*np.cos(k*(x-theta)) for k in j)
def contrast(d,w):
    coeff=abs(np.fft.fft(image(d,w))[1:5])/16
    return np.diff(np.log(coeff),n=3)[0]
assert abs(contrast(0,v))<1.e-12
for d in (.03,.02,.01):
    assert abs(contrast(d,v)/d**4+5)<.06
    ratio=np.max(abs(image(d,v)-image(0,v+d*d)))/d**4
    assert .1<ratio<10
for r in range(1,6):
    z=np.arange(r+1)*.09
    c=np.array([(-1)**i*comb(r,i) for i in range(r+1)])
    for k in range(r):
        assert abs(c@(z**k))<1.e-10
    assert abs(c@(z**r)-(-.09)**r*factorial(r))<1.e-11
    assert np.all(abs(c@np.exp(1j*np.outer(z,j)))>1.e-7)
# Polynomial interpolation can stay bounded even on a collapsing aperture.
for step in (1.e-1,1.e-2,1.e-3):
    points=step*np.arange(4)
    weights=np.linalg.solve(np.vander(points,4,increasing=True),np.sin(points))
    assert np.linalg.norm(weights)<2
print("Width matching, contrasts, noise cancellation and interpolation verified.")
