from sp import test
import sys
for mode in ['xy4','x3']:
    lo,hi=100,1000
    while hi-lo>1:
        mid=(lo+hi)//2
        if test(mid,mode=='xy4')[0]: lo=mid
        else: hi=mid
    print(mode,'largest colorable N',lo,'threshold',hi)
