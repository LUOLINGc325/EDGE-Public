"""Two homogeneous slices of the null endpoint over the generic forcing parameter."""

import os
import subprocess

from flint import nmod_mpoly_ctx

from spatial_contact_certificate import physical_strain_rows
from spatial_null_first_correction import resolved_endpoint_rows


def sliced_forms(rows, codimension):
    prime, sigma, forcing = 1009, 469, 2
    names = tuple("abcde"[:6-codimension])
    section = nmod_mpoly_ctx.get(names, prime)
    coords = section.gens()
    planes = ((967,499,994,662,224), (976,460,678,673,390))
    linear = [sum(c*g for c, g in zip(coeffs, coords)) for coeffs in planes[:codimension]]
    x, W, L, rho, beta, root = linear+list(coords)
    ambient = nmod_mpoly_ctx.get(("x","W","L","rho","beta","angle"), prime)
    forms = []
    for j, row in enumerate(rows):
        terms = {}
        for ex, coeff in row.to_dict().items():
            assert not ex[1] and not any(ex[8:13])
            key = tuple(int(ex[i]) for i in (0,2,3,4,5,6))
            assert sum(key)+key[-1] == 4+j
            phase = int(ex[13]-ex[0]-ex[5]-ex[6]) % 4
            value = int(coeff.p)*pow(int(coeff.q),-1,prime)*pow(sigma,phase,prime)
            terms[key] = (terms.get(key,0)+value*pow(forcing,int(ex[7]),prime)) % prime
        form = ambient.from_dict(terms).compose(x,W,L,rho,beta,root*root)
        assert form.total_degree() == 4+j
        forms.append(form)
    return names, forms


def hilbert_data(names, forms):
    expressions = ",".join(str(form).replace(" ","") for form in forms)
    script = f"""
ring R=1009,({','.join(names)}),dp;
option(redSB,intStrategy);
ideal I={expressions};
ideal G=std(I);
print("DIM "+string(dim(G)));
print("NUM "+string(hilb(G,2)));
quit;
"""
    result = subprocess.run([os.environ.get("SINGULAR", "Singular"), "--no-stdlib", "-q"],
                            input=script, text=True, capture_output=True, check=True)
    output = result.stdout.splitlines()
    dimension, = (int(line[4:]) for line in output if line.startswith("DIM "))
    numerator, = (tuple(map(int,line[4:].split(","))) for line in output if line.startswith("NUM "))
    return dimension, numerator


if __name__ == "__main__":
    rows = resolved_endpoint_rows(physical_strain_rows(), {"m": 1}, 7, leading_only=True)
    dimension, numerator = hilbert_data(*sliced_forms(rows, 2))
    assert dimension == 1 and sum(numerator) == 4
    assert sum(numerator[:13]) == 4
    dimension, numerator = hilbert_data(*sliced_forms(rows, 1))
    assert dimension == 2 and sum(numerator) == 4
    assert sum((1-j)*h for j,h in enumerate(numerator)) == 142
    assert sum((145-j)*h for j,h in enumerate(numerator) if j <= 144) == 4*144+142
    print("The two generic-fiber section bounds are 4 and 4d+142 in high degree.")
