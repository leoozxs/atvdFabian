def DpN(d):
    n = (100 - d) * 1.5
    return n

def DpC(d):
    c = 100 - (d * 2 / 3)
    return c

def CpN(c):
    n = c * 0.33
    return n

def NpC(n):
    c = n * (100 / 33)
    return

def RpC(r):
    c = (r - 7.5) * 40 / 21
    return c

def CpR(c):
    r = (c * 21 / 40) + 7.5
    return r

def FpK(f):
    k = (f - 32) *- 5/9 + 273.15
    return k

def KpF(k):
    f = (k - 273.15) * 9/5 + 32
    return f

def KpC(k):
    c = k - 273.15
    return c

def CpK(c):
    k = c + 273.15
    return k

def FpC(f):
    c = (f - 32) * 5 / 9
    return c

def CpF(c):
    f = (c * 9 / 5) + 32
    return f

def RmpC(rm):
    c = rm * 1.25
    return c

def CpRm(c):
    rm = c * 0.8
    return rm

def RkpC(rk):
    c = (rk - 491.67) * 5 / 9
    return c

def CpRk(c):
    rk = (c * 9 / 5) + 491.67
    return rk
