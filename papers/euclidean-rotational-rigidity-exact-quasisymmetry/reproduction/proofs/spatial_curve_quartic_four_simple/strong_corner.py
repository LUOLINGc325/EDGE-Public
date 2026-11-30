from strong_linear import *
def write():
 ds=strong_fs(2);ts={k:strong_convert(f)for k,f in files('strong',4).items()}
 fs=[special(f) for f in [ds['D0'],ds['D1'],*[ts[k] for k in ['T9','T8','T7','T6','T3','T4']]]];fs=[prim_exact(f) for f in fs if f]
 # The symbol 's' in special(f) now denotes u.  r=-1/[(d+1)u].
 st='option(redSB);ring R=(0,d),(j,M,s),dp;minpoly=9*d^2+10*d-3;ideal I='+','.join(map(str,fs))+',j*s*((d+1)*s+1)*((d+1)*s+1-d)-1;ideal G=std(I);size(G);dim(G);G;quit;'
 Path('strong_corner.sing').write_text(st)
if __name__=='__main__':write()
