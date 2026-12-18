from t4odd import tile_t
from tt import PIECES
import time,sys
for m,n in eval(sys.argv[2]):
    t=time.time(); r=tile_t(PIECES[sys.argv[1]],m,n,60); print(sys.argv[1],m,n,{True:'Y',False:'N',None:'?'}[r],round(time.time()-t,1),flush=True)
