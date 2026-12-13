"""定理 9 的高精度数值例子。运行 python phase.py，需 mpmath 1.3.0。

所有检验都限于列出的参数和采样点。高精度浮点复算不构成证明。
"""
import mpmath as m

m.mp.dps = 75
M, fmt, tol = m.mpf, m.nstr, m.mpf("1e-48")
one = M(1)


def check(condition, label):
    if not condition:
        raise ArithmeticError(label)


def root(f, a, b):
    """在已知的异号区间上二分，端点也允许是根。"""
    a, b = M(a), M(b)
    fa, fb = f(a), f(b)
    if fa == 0:
        return a
    if fb == 0:
        return b
    check(fa * fb < 0, ("根未被夹住", a, b, fa, fb))
    for _ in range(235):
        c = (a + b) / 2
        fc = f(c)
        if fc == 0:
            return c
        if fc * fa > 0:
            a = c
        else:
            b = c
    return (a + b) / 2


def minima(p, coeff):
    """独立消去第二坐标，枚举 f' 在各严格凸区间上的零点。"""
    alpha, beta, h, k = coeff
    n = p - 1
    def y(x):
        return m.sign(x + k) * (abs(x + k) / beta) ** (1 / n)
    def slope(x):
        return alpha * m.sign(x) * abs(x)**n - h - y(x)
    level = (beta**(-1 / n) / (alpha * n**2)) ** (n / (p - 2))
    def curvature(x):
        return abs(x)**n * abs(x + k) - level

    # 先把外侧搜索端点推到两个最外的拐点和驻点以外。
    check(k <= 0, "本例中 k 应非正")
    B = 2 + abs(k)
    while min(curvature(-B), curvature(B), -slope(-B), slope(B)) <= 0:
        B *= 2
    intervals = [(-B, root(curvature, -B, 0)), (root(curvature, -k, B), B)]
    mid = -k * n / p
    if curvature(mid) > 0:
        intervals.append((root(curvature, 0, mid), root(curvature, mid, -k)))
    candidates = []
    for lo, hi in intervals:
        if slope(lo) < 0 < slope(hi):
            x = root(slope, lo, hi)
            value = alpha * abs(x)**p / p - h*x - n * beta * abs(y(x))**p / p
            candidates.append((value, x, y(x)))
    bottom = min(candidates)[0]
    return bottom, [(x, y) for val, x, y in candidates if abs(val-bottom) < tol]


def run(p, q):
    p, q = M(p), M(q)
    n, r, K = p-1, q/p, q*(q-1)/(p*(p-1))
    kap = K/r**2
    errors = dict.fromkeys(("接点", "极小点", "三矩", "等代价", "对偶", "端点"), M(0))

    def test(kind, *residuals):
        err = max(map(abs, residuals))
        check(err < tol, (p, q, kind, err))
        errors[kind] = max(errors[kind], err)

    def branch(rho):
        D = (1+rho)/(1+rho**n)
        u = D**(1/(p-2))
        v, lam = rho*u, u*(D-rho)
        # 牛顿法从上方求唯一非负根，避开嵌套二分。
        w = lam
        for _ in range(100):
            if abs(w**n+w-lam) < m.eps*32:
                break
            w -= (w**n+w-lam)/(n*w**(n-1)+1)
        test("接点", w**n+w-lam)
        def G(x, y):
            return (abs(x)**p+abs(y)**p)/p-x*y-lam*(x-y)
        return u, v, w, lam, G(u, v)-G(w, -w)

    rc = root(lambda a: n*a**((p-2)/2)*(1+a)/(1+a**n)-1, 0, 1)
    check(branch(rc)[4] > 0 > branch(one)[4], "共存参数的两端符号")
    rs = root(lambda a: branch(a)[4], rc, 1)
    u, v, w, lam, gap = branch(rs)
    test("接点", gap)
    s, d, R0 = (u+v)/2, (u-v)/2, w/u
    tau0 = root(lambda t: s*s-(d+t*w)**2-(1+t)*(u*v-t*w*w)/kap, 0, u*v/w**2)
    # 在共存点稍往外另取一点，检验此时仅剩异号极小点。
    _, _, w1, lam1, _ = branch((rc+rs)/2)
    _, after = minima(p, (one, one, lam1, -lam1))
    check(len(after) == 1, "共存后极小点数")
    test("极小点", after[0][0]-w1, after[0][1]+w1)

    def first(a):
        x, y, _, h, _ = branch(a)
        z = m.sqrt((x-y)**2+4*x*y/kap)/(x+y)
        return (one, one, h, -h), [((1+z)/2, x, y), ((1-z)/2, -y, -x)]

    def second(t):
        z = m.sqrt((d+t*w)**2+(1+t)*(u*v-t*w*w)/kap)/s
        den = 2*(1+t)
        return (one, one, lam, -lam), [((1+z)/den, u, v), ((1-z)/den, -v, -u),
                                     (t/(1+t), w, -w)]

    def third(R):
        def A(a):
            deriv = m.sign(a)*abs(a)**n
            return ((1-abs(a)**p)/p-deriv*(1-a))/((1-a)*(1-deriv))
        L = root(lambda b: A(-b)-A(R), 0, 1)
        alpha, beta = (1+L)/(1-R**n), (1-R)/(1+L**n)
        h, k = alpha-L, -R-beta
        S = h+k*(alpha/beta)**(1/p)
        if R == R0:
            test("接点", L-v/w, S)
        else:
            check(S > 0, "第三段选择条件")
        pi = root(lambda a: a*L-(1-a)*R-kap*(a+(1-a)*R)*(a*L-(1-a)), 1/(1+L), 1)
        return (alpha, beta, h, k), [(pi, one, L), (1-pi, R, -one)]

    def evaluate(data, n_atom, n_min):
        coeff, atoms = data
        alpha, beta, h, k = coeff
        bot, points = minima(p, coeff)
        check(len(points) == n_min, ("全局极小点数", points))
        test("三矩", sum(a for a, x, y in atoms)-1)
        check(all(a >= -tol for a, x, y in atoms), "概率非负")
        atoms = [(a, x, y) for a, x, y in atoms if a > tol]
        check(len(atoms) == n_atom, "正概率原子数")
        for _, x, y in atoms:
            test("极小点", min(max(abs(x-X), abs(y-Y)) for X, Y in points))
            check(n**2*alpha*beta*abs(x*y)**(p-2) > 1, "支撑点 Hessian")
        mu, nu = (sum(a*z[i] for a, *z in atoms) for i in (0, 1))
        check(min(mu, nu) > 0, "均值为正")
        law = [(a, r*x/mu, r*y/nu) for a, x, y in atoms]
        def E(fun):
            return m.fsum(a*fun(z, b) for a, z, b in law)
        test("三矩", E(lambda z,b: z)-r, E(lambda z,b: b)-r, E(lambda z,b: z*b)-K)
        cost = E(lambda z,b: abs(z)**p)
        T = (cost/E(lambda z,b: abs(b)**p))**(1/p)
        test("等代价", cost-E(lambda z,b: abs(T*b)**p))
        # 将消元得到的最小函数值代入期望不等式，复算代价的对偶下界。
        dual = p*(bot+kap*mu*nu+h*mu+k*nu)/(alpha*(mu/r)**p+beta*(nu/(r*T))**p)
        test("对偶", cost-dual)
        return T, cost, sorted(law), len(points)

    def join(left, right):
        test("接点", left[0]-right[0], left[1]-right[1])
        for a, b in zip(left[2], right[2]):
            test("接点", *(x-y for x, y in zip(a, b)))

    top = evaluate(first(one), 2, 2)
    test("端点", top[0]-1, top[1]-K**(p/2))
    upper = evaluate(first(rs), 2, 3)
    lower = evaluate(second(tau0), 2, 3)
    join(upper, evaluate(second(M(0)), 2, 3))
    join(lower, evaluate(third(R0), 2, 3))
    check(0 < lower[0] < upper[0] < 1, "两个阈值次序")

    rows = [("起点", top), ("第一段", evaluate(first((1+rs)/2), 2, 2)),
            ("t_+", upper), ("第二段", evaluate(second(tau0/2), 3, 3)),
            ("t_-", lower), ("第三段", evaluate(third((1+R0)/2), 2, 2)),
            ("近零", evaluate(third(1-M("1e-7")), 2, 2))]
    check(all(a[1][0] > b[1][0] for a,b in zip(rows, rows[1:])), "采样点 T 的次序")
    check(abs(rows[-1][1][1]-r**p) < M("1e-10") and rows[-1][1][0] < M("1e-5"),
          "靠近零端的数值")
    print(f"\np={fmt(p,5)}, q={fmt(q,5)}    C(0)={fmt(r**p,16)}")
    print(f"ρ_c={fmt(rc,16)}  ρ_*={fmt(rs,16)}  λ_*={fmt(lam,16)}")
    print(f"τ_*={fmt(tau0,16)}  R_*={fmt(R0,16)}  t_-={fmt(lower[0],16)}  t_+={fmt(upper[0],16)}")
    print("位置                 T                    C(T)       原子数/极小点数")
    for label, (t, c, law, count) in rows:
        print(f"{label}{' '*(8-len(label)-sum(ord(ch)>127 for ch in label))}"
              f"{fmt(t,16):>21}  {fmt(c,16):>22}           {len(law)}/{count}")
    print("最大绝对残差  "+"  ".join(f"{key} {fmt(val,3)}" for key,val in errors.items()))


if __name__ == "__main__":
    print("定理 9 的浮点示例，非证明。mpmath", m.__version__, "，75 位十进制精度，残差限 1e-48。")
    print("每段内部取参数中点，近零行取 R=1−10⁻⁷。接点比较两侧的 T、代价及归一化联合律。")
    print("极小点由一维消元独立搜索。三矩指 E Z、E W、E ZW，等代价比较两个 p 次矩。")
    for pair in [("2.5", "4"), ("3", "6"), ("4", "8"), ("5.5", "8.25")]:
        run(*pair)
    print("\n列出的全部样例通过。")
