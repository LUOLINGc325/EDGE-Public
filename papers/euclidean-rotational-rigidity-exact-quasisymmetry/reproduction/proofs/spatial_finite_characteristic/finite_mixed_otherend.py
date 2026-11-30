"""Normal pivots on the second x=r+2 sheet, beta=infinity."""
from finite_mixed_W import decode,Path
from finite_mixed_fibre_pivots import *
def check(tag,z):
    assert z
    n=max(k[1] for k in z.n.to_dict());d=max(k[1] for k in z.d.to_dict());assert d-n=={'shape':0,'X_p':2,'dr':0,'mixed-W-0.txt':1,'mixed-lag-h40.txt':-1,'mixed-wsol-h40.txt':-1}[tag];print(tag,'p_inf order',d-n,flush=True)
def main():
    J,c=setup();rows=[c[:3]]
    for j in range(2):
        row=rows[-1];rows.append([adv(row[j],0)+sum((row[k]*J[k][j] for k in range(3)),F()) for j in range(3)])
    check('shape',determinant(rows));check('X_p',X.der(1));check('dr',r0)
    for tag in ('mixed-W-0.txt','mixed-lag-h40.txt','mixed-wsol-h40.txt'):check(tag,decode(Path(tag).read_text()))
    T=rr*(rr+2);D=pp**2-2*pp+2*T;Ln=pp**2/D
    assert not adv(Ln,0)+K*Ln;print('normalized scale p^2/Delta',flush=True)
if __name__=='__main__':main()
