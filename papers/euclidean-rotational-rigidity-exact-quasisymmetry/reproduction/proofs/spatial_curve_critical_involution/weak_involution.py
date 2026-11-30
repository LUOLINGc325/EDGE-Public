"""Exact parity and all integral resonances for the two regular critical centres."""
import sympy as s
import spatial_curve_polar_faces as f

def main():
    raw=f.rows('strong')
    assert f.profile_names[7]=='h03' and f.profile_names[10]=='h13'
    for name,row in zip(('D','F2','T'),raw):
        retained=[e for e in row.to_dict() if not e[17] and not e[20]]
        par={int(e[0]+sum(e[6:10]))%2 for e in retained}
        print(name,'terms',len(retained),'parities',par,flush=True)
        assert len(par)==1
    r=s.Symbol('r')
    for Z,roots in [(-s.Rational(1,36),{5}),(s.Rational(5,2332),{-3})]:
        radial=s.Poly((32*r*r-80*r-160)*Z-r,r).clear_denoms()[1].primitive()[1]
        angular=s.Poly(-32*Z*r**3+(432*Z+1)*r**2-1440*Z*r+256*Z-29,r).clear_denoms()[1].primitive()[1]
        assert not any(q>0 for q in radial.ground_roots())
        assert set(angular.ground_roots())==roots
        print('Z',Z,'radial',radial.as_expr(),'angular',s.factor(angular.as_expr()),flush=True)
if __name__=='__main__':main()
