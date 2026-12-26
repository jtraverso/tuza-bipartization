"""Cross-check the projection on actual grids of three order-59 profiles."""
import numpy as np
from transfer59 import ADJUST, eliminate, projection, records, v

sample = {(220,856),(189,876),(98,863)}
rows = [z for z in v.window() if z[:2] in sample]
v.require(len(rows)==len(sample),"sample")
tests = []
for i in (1,26,38):
    stage,width,rec = records[i]
    inc = (ADJUST.get(i,0)+2)//3
    rec[1][:-3] = [x+inc for x in rec[1][:-3]]
    record = v.evaluate(width, [0]*34, rec, stage)
    tests.append((i,stage,v.Certificate(width,[(stage,record)])))
for r,m,U,V,T,*_ in rows:
    data = projection([(r,m,U,V,T)])
    grid = v.Grid(r,m,U,V,T)
    v.require(len(grid.u)==sum(data[-1]),"count")
    for i,stage,cert in tests:
        lookup = np.zeros((V+1,T+1),bool)
        lookup[data[2],data[3]] = eliminate(data,stage,cert)
        predicted = lookup[grid.v,grid.t]
        direct = cert.excluded(grid)
        v.require(not np.any(predicted & ~direct),"false positive")
        print("PASS",r,m,i,"projected",int(predicted.sum()),"direct",int(direct.sum()),flush=True)
