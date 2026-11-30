"""Exclude a lift through the unit-forcing point of the known characteristic family."""

from flint import nmod_mat

from spatial_null_ramification_certificate import (
    coefficient, inverse_number, one, physical_weights, prime, remainders, sigma, t, zero,
)


def base_family(n, precision):
    """The exact epsilon=0 family with k=1/(2n), at Z=-i, W=2, L=1."""
    reduction = t**(precision+1)
    reciprocal = inverse_number(int(n(0,0)))*one
    for _ in range((precision+2).bit_length()):
        reciprocal = reciprocal*(2-n*reciprocal) % reduction
    k = inverse_number(2)*reciprocal
    rho = -3*inverse_number(5)*(1-k)
    omega = -sigma*(rho+4)
    Y = -sigma*(15-5*rho-4*rho*rho-3*k)*inverse_number(2)
    shift = 2*rho*omega+inverse_number(2)*(3*omega+(22-7*rho)*sigma+18*540-28*540)
    return [a % reduction for a in (rho,omega,Y+shift)]


def verify():
    rows = physical_weights()
    n0 = inverse_number(2)*one
    fixed = base_family(n0,0)

    def evaluate(n, angular, epsilon, precision, audit=False):
        return remainders(rows,n,angular,precision,audit,endpoint_epsilon=epsilon,last=6)

    columns = []
    for i in range(3):
        angular = fixed.copy()
        if i < 2:
            angular[i] += t
        residuals = evaluate(n0,angular,t if i == 2 else zero,1)
        columns.append([coefficient(value,1) for value in residuals[:3]])
    jac = nmod_mat(list(map(list,zip(*columns))),prime)
    assert jac == nmod_mat([[286,990,145],[931,590,272],[893,180,163]],prime)
    solve = jac.inv()

    def reduce_three(n, v, precision):
        angular = [a+i*v for a,i in zip(base_family(n,precision),(744,59,1))]
        epsilon = zero
        for j in range(1,precision+1):
            residuals = evaluate(n,angular,epsilon,j)
            rhs = nmod_mat([[-coefficient(value,j)] for value in residuals[:3]],prime)
            correction = solve*rhs
            angular[0] += int(correction[0,0])*t**j
            angular[1] += int(correction[1,0])*t**j
            epsilon += int(correction[2,0])*t**j
        return evaluate(n,angular,epsilon,precision,audit=True)

    # Dividing by the free displacement v is legitimate on a lift with epsilon nonzero.
    derivative = reduce_three(n0,t,2)
    assert derivative[:3] == [zero]*3
    assert derivative[3] == 459*t*t
    v = 718*t*t+928*t**3+380*t**4
    residuals = reduce_three(n0+t,v,6)
    assert residuals[:4] == [zero]*4
    assert residuals[4:] == [int(718*a % prime)*t**6 for a in (873,377,836)]
    print("The first four equations select a single local curve. Three further physical residuals exclude it.")


if __name__ == "__main__":
    verify()
