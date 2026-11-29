"""Independent visible-hemisphere quadrature for preliminary stellar inversion result.
No analytic p_l / q_l multipliers are used to build these matrices.
"""
import json, math
from pathlib import Path
import numpy as np
from scipy.special import lpmv, gammaln
from numpy.polynomial.legendre import leggauss

ROOT=Path(__file__).resolve().parents[1]/'results'
ROOT.mkdir(exist_ok=True)
u,wu=leggauss(64); mu=(u+1)/2; wmu=wu/2
nphi=160; az=2*np.pi*np.arange(nphi)/nphi

def quad_block(L,m,c):
    si=np.sqrt(1-c*c)
    o=np.array([si,0.,c]); ex=np.array([0.,1.,0.]); ey=np.array([c,0.,-si])
    p=mu[:,None,None]*o+np.sqrt(1-mu[:,None,None]**2)*(np.cos(az)[None,:,None]*ex+np.sin(az)[None,:,None]*ey)
    longitude=np.arctan2(p[:,:,1],p[:,:,0]); z=np.clip(p[:,:,2],-1,1)
    weights=(wmu*mu)[:,None]*(2*np.pi/nphi)
    mat=[]
    for ell in range(m,L+1):
        norm=np.exp(.5*(np.log((2*ell+1)/(4*np.pi))+gammaln(ell-m+1)-gammaln(ell+m+1)))
        h=norm*lpmv(m,ell,z)*np.exp(1j*m*longitude)
        mat.append([np.sum(weights*h),np.sum(weights*h*(p@ex)),np.sum(weights*h*(p@ey))])
    return np.array(mat).T

def rank(a):
    sv=np.linalg.svd(a,compute_uv=False)
    return int(np.sum(sv>2e-10))

out={'method':'direct visible-hemisphere Gauss-Legendre x uniform-azimuth quadrature, not multiplier formulas','ranks':[]}
for c in (1/3,0.,np.sqrt(32/65),1/np.sqrt(7)):
  for L in range(0,11):
    rs=[]; ps=[]; ats=[]
    for m in range(L+1):
      B=quad_block(L,m,c)
      rs.append(rank(B)); ps.append(rank(B[:1,:]));ats.append(rank(B[1:,:]))
    total=lambda a:a[0]+2*sum(a[1:])
    out['ranks'].append({'cos_i':float(c),'L':L,'block_ranks':rs,'joint':total(rs),'photo':total(ps),'astro':total(ats)})

# The analytic Wronskian is independently checked by direct forward matrices.
mins=[]
for c in (.08,.2,1/3,.6,.9,.98):
  for m in range(1,9):
    r=max(3,m)
    if r%2==0:r+=1
    B=quad_block(r+2,m,c)
    pair=B[:,[r-m,r+2-m]]
    mins.append({'cos_i':c,'m':m,'degrees':[r,r+2],'photo_max_abs':float(np.max(np.abs(pair[0,:]))),'astro_singular_min':float(np.min(np.linalg.svd(pair[1:,:],compute_uv=False)))})
out['invisible_pair_checks']=mins
out['largest_photo_leak']=max(r['photo_max_abs'] for r in mins)
out['min_invisible_astro_singular']=min(r['astro_singular_min'] for r in mins)
(ROOT/'stellar_candidate_quadrature.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'ranks':[r for r in out['ranks'] if r['cos_i']==1/3],'exceptional':[r for r in out['ranks'] if r['cos_i'] not in (0.,1/3) and r['L'] in (3,4)],'photo_leak_max':out['largest_photo_leak'],'min_pair_singular':out['min_invisible_astro_singular']},indent=2))
