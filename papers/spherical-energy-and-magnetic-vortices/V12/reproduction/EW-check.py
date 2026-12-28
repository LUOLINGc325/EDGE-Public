from runpy import run_path
lib = run_path("DY-check.py")
F, A, H, N, S, T = (lib[k] for k in ("F", "A", "H", "N", "S", "T"))
product, start, advance = (lib[k] for k in ("product", "start", "advance"))
lo, hi = lib["lo"], lib["hi"]
m, r = int((lo+hi)*S/2), 2+int((hi-lo)*S/2)
U, V = ((S,0),(m,r)), ((S,0),(-m,r))
C = D = 0
for _ in range(int(T*H)):
    a, b, w = start(U), start(V), []
    for k in range(N-1):
        d = H*H*(k+1)*(k+2)
        w.append(product(a,b,k,1))
        a.append(product(w,b,k,d))
        b.append(product(w,a,k,d))
    for arr in (a,b):
        for k in range(N+1):
            x, dx = product(arr,arr,k,k+1)
            C += x
            D += dx
    U, V = advance(a), advance(b)
q0 = F(A,H)
err = 2*T*A*A*q0**(N+1)/(1-q0)
J0, J1 = F(C-D,S*H)-err, F(C+D,S*H)+err
u0, u1 = lib["bounds"](U[0])
assert F("857.30208240886407894993204798") < J0 <= J1 < F("857.30208240886407894993204799")
assert F("16.92880316117274797466001391") < u0 <= u1 < F("16.92880316117274797466001392")
b0 = F("1.3736208732817442971597842756845042")
b1 = b0 + F(1,10**34)
assert b0**4 < 2*lo**2-1 < 2*hi**2-1 < b1**4
E = F(1,10**44)
t0, t1 = F("0.07912369462325420796"), F("0.07912369462325420797")
assert t0 < (J0-u1**3/(3*b0**2))/(2*b1)
assert t1 > (J1-(u0-E)**3/(3*b1**2)+E)/(2*b0)
assert F("2.361844814440913277") < F("1.72917500720008937976")**2/(16*t1)
assert F("2.361844814440913278") > F("1.72917500720008937977")**2/(16*t0)
