"""Exact all-profile terminal: a 5x5 determinant at r=1 and r=2, from the physical rows."""
from finite_Hone_terminal import rec,R,I,J,O,pr
from flint import fmpq,fmpq_mat
def main():
    rows=[*rec(fmpq(1)),*rec(fmpq(2))];columns=(I*pr['h12']**2,I*pr['h12'],I*pr['h22'],J,I);keys=[next(iter(q.to_dict())) for q in columns];witness=[]
    for z in rows:
        data=z.to_dict();assert set(data)==set(keys)
        if len(witness)<5:witness.append([data[key] for key in keys])
    det=fmpq_mat(witness).det();P=1009;mod=int(det.p)*pow(int(det.q),-1,P)%P;assert mod==832
    print('all-angular exact supports, order-six determinant',mod,'mod',P,flush=True)
if __name__=='__main__':main()
