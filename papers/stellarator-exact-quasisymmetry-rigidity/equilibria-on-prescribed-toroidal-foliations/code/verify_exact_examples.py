"""Compute exact Grad–Shafranov and signed circular-shell certificates."""

import json
from fractions import Fraction


def require(condition, message):
    if not condition:
        raise ValueError(message)


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponents, coefficient in polynomial.items():
            result[exponents] = result.get(exponents, 0) + coefficient
    return {powers: value for powers, value in result.items() if value}


def multiply(left, right):
    result = {}
    for (lr, lz), left_coefficient in left.items():
        for (rr, rz), right_coefficient in right.items():
            powers = (lr + rr, lz + rz)
            result[powers] = result.get(powers, 0) + left_coefficient * right_coefficient
    return {powers: value for powers, value in result.items() if value}


def scale(polynomial, factor):
    return {powers: factor * value for powers, value in polynomial.items() if factor * value}


def derivative(polynomial, coordinate):
    result = {}
    for powers, value in polynomial.items():
        degree = powers[coordinate]
        if degree:
            new_powers = list(powers)
            new_powers[coordinate] -= 1
            result[tuple(new_powers)] = value * degree
    return result


def axis_value(polynomial):
    return sum(coefficient for powers, coefficient in polynomial.items() if powers[1] == 0)


def solovev_certificates():
    radial = {(1, 0): 1}
    u = {(2, 0): 1, (0, 0): -1}
    records = []
    for coefficient, expected in ((1, 10), (4, 16)):
        flux = add(multiply(u, u), {(2, 2): coefficient})
        flux_r = derivative(flux, 0)
        flux_z = derivative(flux, 1)
        rr = derivative(flux_r, 0)
        rz = derivative(flux_r, 1)
        zz = derivative(flux_z, 1)
        radius_times_operator = add(multiply(radial, add(rr, zz)), scale(flux_r, -1))
        require(radius_times_operator == {(3, 0): expected}, "Grad–Shafranov identity")
        require(axis_value(flux_r) == axis_value(flux_z) == 0, "magnetic axis")
        hessian = [[axis_value(rr), axis_value(rz)], [axis_value(rz), axis_value(zz)]]
        require(hessian == [[8, 0], [0, 2 * coefficient]], "axis Hessian")
        record = {
            "axis_hessian": hessian,
            "coefficient_of_R_squared_z_squared": coefficient,
            "coefficient_of_R_squared_in_operator": expected,
            "pressure_derivative_at_unit_permeability": -expected,
        }
        if coefficient == 4:
            v = {(1, 1): 2}
            radial_squared = multiply(radial, radial)
            for coordinate, expected_velocity in (
                (u, scale(multiply(radial_squared, v), -8)),
                (v, scale(multiply(radial_squared, u), 8)),
            ):
                velocity_times_radius = add(
                    multiply(derivative(coordinate, 1), flux_r),
                    scale(multiply(derivative(coordinate, 0), flux_z), -1),
                )
                require(velocity_times_radius == expected_velocity, "winding velocity")
            exponent = Fraction(-3, 2)
            mean_slope = exponent * (exponent - 1) / 2 * Fraction(1, 2)
            require(mean_slope == Fraction(15, 16), "winding mean")
            record["coefficient_of_flux_in_winding_mean"] = str(mean_slope)
            record["axis_derivative_of_F_times_iota"] = str(-8 * mean_slope)
        records.append(record)
    return records


def circular_shell_certificates():
    radii = [Fraction(1), Fraction(2), Fraction(3)]
    geometry_weights = [Fraction(weight, 16) for weight in (5, -8, 3)]
    require(sum(geometry_weights) == 0, "geometry constant moment")
    require(sum(w * r**2 for w, r in zip(geometry_weights, radii)) == 0, "geometry radius moment")
    require(sum(abs(w) for w in geometry_weights) == 1, "geometry weight normalization")
    geometry_residual = sum(w * (2 + 4 / r) for w, r in zip(geometry_weights, radii))
    require(geometry_residual == Fraction(1, 2), "geometry witness")

    force_weights = [Fraction(weight, 44) for weight in (1, -16, 27)]
    require(sum(abs(w) for w in force_weights) == 1, "force weight normalization")
    for power in (2, 3):
        require(sum(w / r**power for w, r in zip(force_weights, radii)) == 0, "force moment")
    force_residual = sum(force_weights)
    require(force_residual == Fraction(3, 11), "force witness")

    left, right = radii[0], radii[-1]
    d0 = left * right * (left + right) / (left**2 + left * right + right**2)
    center = 3 * d0 / 2
    require(left < center < right, "interior extremum")
    bottom = (left - d0) / left**3
    top = (center - d0) / center**3
    require(bottom == (right - d0) / right**3, "equal endpoint values")
    amp = 2 / (top + bottom)
    e_plus = (top - bottom) / (top + bottom)
    nodes = (left, center, right)
    errors = [1 - amp * (r - d0) / r**3 for r in nodes]
    require(errors == [e_plus, -e_plus, e_plus], "alternation")
    require(e_plus == Fraction(1225, 3169), "increasing pressure minimax")
    u = Fraction(5832, 3169)
    v_prime = Fraction(-73872, 3169)
    require(-4 * u == -amp * d0 and -2 * u - v_prime / 2 == amp, "physical attainment")

    e_minus = (right**2 - left**2) / (right**2 + left**2)
    require(e_minus == Fraction(4, 5), "decreasing pressure minimax")
    t = Fraction(1, 2)
    require(e_plus == t**2 * (9 - t**2)**2 / (54 - 27 * t**2 + 36 * t**4 + t**6),
            "whole-shell increasing pressure formula")
    require(e_minus == 2 * t / (1 + t**2), "whole-shell decreasing pressure formula")
    return {
        "geometric_residual_lower_bound": str(geometry_residual),
        "normal_force_residual_lower_bound": str(force_residual),
        "increasing_pressure_minimax": str(e_plus),
        "decreasing_pressure_minimax": str(e_minus),
        "increasing_pressure_alternation_radii": [str(r) for r in nodes],
    }


if __name__ == "__main__":
    result = {
        "circular_shell": circular_shell_certificates(),
        "solovev": solovev_certificates(),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
