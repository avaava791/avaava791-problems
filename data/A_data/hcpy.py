import subprocess, resource
def _pre(): resource.setrlimit(resource.RLIMIT_STACK,(resource.RLIM_INFINITY,resource.RLIM_INFINITY))
def hamcycle(labels, compat, exhaustive=False, maxsteps=2000000, tries=50, timeout=120):
    labels=list(labels); n=len(labels); idx={v:i for i,v in enumerate(labels)}
    lines=[str(n)]
    for a in labels:
        nb=[idx[b] for b in labels if b!=a and compat(a,b)]
        lines.append(' '.join(map(str,[len(nb)]+nb)))
    args=['/root/npA/hc','0' if exhaustive else '1', '0' if exhaustive else str(maxsteps), str(tries)]
    try:
        out=subprocess.run(args,input='\n'.join(lines),capture_output=True,text=True,timeout=timeout,preexec_fn=_pre).stdout.split()
    except subprocess.TimeoutExpired: return ('TIMEOUT',None)
    if not out: return ('ERR',None)
    if out[0]=='FOUND':
        cyc=[labels[int(i)] for i in out[1:]]
        for i in range(n): assert compat(cyc[i],cyc[(i+1)%n])
        return ('FOUND',cyc)
    return (out[0],None)
