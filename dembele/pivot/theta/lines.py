"""Assemble the 17 F16-lines in each script-24 module over the unramified ring."""
import argparse

from recognize import P, load, modulus, mul, weights, test


def scalar_coordinates(i):
    # Same polynomial and ordered generator candidates as in script 24.
    g = {1: 0x139, 2: 0x1d7}[i]
    def prod(a,b):
        c = 0
        while b:
            if b & 1:
                c ^= a
            b >>= 1
            a <<= 1
            if a & 256:
                a ^= g
        return c

    def power(a,n):
        v = 1
        for _ in range(n):
            v = prod(a,v)
        return v

    assert power(2,17)==1
    gen = next(c for c in [3,7,11,13,19,37]
               if all(power(c,255//p)!=1 for p in (3,5,17)))
    e = next(j for j in range(17) if power(prod(gen,power(2,j)),15)==1)
    q = prod(gen,power(2,e))
    # Select a primitive scalar with minimum polynomial x^4+x+1.
    d = next(j for j in range(1,15) if power(q,4*j)^power(q,j)^1 == 0)
    return e, d


def exponent(i):
    return scalar_coordinates(i)[0]


class Unramified:
    def __init__(self,n):
        self.m = P**n
        self.phi = modulus()
        self.tr = weights(self.phi)
        x = [0,1]+[0]*15
        y = self.power(x,P)
        # Lift Frobenius by Newton on the monic modulus.
        for k in range(n.bit_length()):
            z = self.evaluate(self.phi,y)
            dz = self.evaluate([i*c for i,c in enumerate(self.phi)][1:],y)
            if k == 0:
                inv = self.power(dz,P**17-2)
            tmp = self.mul(dz,inv)
            inv = self.mul(inv,[2-tmp[0]]+[-c for c in tmp[1:]])
            y = self.sub(y,self.mul(z,inv))
        assert not any(self.evaluate(self.phi,y))
        self.cols = [self.power(y,i) for i in range(17)]
        self.orbit(x)

    def add(self,a,b):
        return [(u+v)%self.m for u,v in zip(a,b)]

    def sub(self,a,b):
        return [(u-v)%self.m for u,v in zip(a,b)]

    def mul(self,a,b):
        return mul(a,b,self.phi,self.m)

    def power(self,a,n):
        y = [1]+[0]*16
        while n:
            if n%2:
                y = self.mul(y,a)
            a = self.mul(a,a)
            n //= 2
        return y

    def evaluate(self,poly,a):
        v = [0]*17
        for c in reversed(poly):
            v = self.mul(v,a)
            v[0] = (v[0]+c)%self.m
        return v

    def frob(self,a):
        return [sum(u*v for u,v in zip(a,col))%self.m for col in zip(*self.cols)]

    def trace(self,a):
        return sum(t*v for t,v in zip(self.tr,a))%self.m

    def orbit(self,a):
        vs = [a]
        for _ in range(16):
            vs.append(self.frob(vs[-1]))
        assert self.frob(vs[-1])==a
        assert [sum(col)%self.m for col in zip(*vs)]==[self.trace(a)]+[0]*16
        return vs

    def points(self,values,i):
        # Order the 15 points on the line by a fixed primitive scalar.
        e,d = scalar_coordinates(i)
        line = [self.orbit(values[i,j])[(e*j)%17] for j in range(15)]
        return [line[(d*j)%15] for j in range(15)]

    def line(self,values,i):
        # Representatives c^j W, shifted to the F16-line through W.
        y = [0]*17
        for z in self.points(values,i):
            y = self.add(y,z)
        assert self.trace(y)==sum(self.trace(values[i,j]) for j in range(15))%self.m
        return y


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("files",nargs="+")
    ap.add_argument("--hold",type=int,default=16)
    args=ap.parse_args()
    n,values=load(args.files)
    R=Unramified(n)
    L1,L2=[R.line(values,i) for i in [1,2]]
    for i,v in enumerate([L1,L2],1):
        print("set",i,"shift",exponent(i),"distinct mod 31",len({tuple(a%31 for a in w) for w in R.orbit(v)}))
    for shift,b in enumerate(R.orbit(L2)):
        z=R.add(L1,b)
        r=test(R.trace(R.mul(z,z)),n,args.hold)
        if r is not None:
            print("combined lines: shift",shift,"second moment",r)


if __name__=="__main__":
    main()
