from fast_universal_physical import *
for j,pr in enumerate(eliminate()):
 for f,p in enumerate(pr):
  init,full=cut(p)
  extras=[key for key,x in full.items() if key[8]==0 and key[7]>0 and key[4]==key[6]==0 and x]
  print(j,f,extras[:4],len(extras),flush=True);assert not extras
print('Q and shear equal the generic-curvature physical ordinary homogeneous system',flush=True)
