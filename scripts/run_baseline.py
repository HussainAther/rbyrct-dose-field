import numpy as np
from pathlib import Path
from rbyrct_common import target_centered_candidates, save_json

def raster_cost(rows, n=64):
    grid=np.zeros((n,n),float)
    lo,hi=-50,50
    for r in rows:
        s=np.array(r["source"]); d=np.array(r["detector"])
        for t in np.linspace(0,1,180):
            p=s+t*(d-s)
            x=int(np.clip((p[0]-lo)/(hi-lo)*(n-1),0,n-1))
            z=int(np.clip((p[2]-lo)/(hi-lo)*(n-1),0,n-1))
            grid[z,x]+=1
    return grid

def main():
    rows=target_centered_candidates()
    hits=[r for r in rows if r["hit"]]
    selective=sorted(hits,key=lambda r:-r["path_mm"])[:24]
    conventional=rows[:min(300,len(rows))]
    g0=raster_cost(conventional); g1=raster_cost(selective)
    out={"model_level":"0_ray_count_proxy","conventional_sum":float(g0.sum()),
         "selective_sum":float(g1.sum()),"selective_rays":len(selective),
         "conventional_rays":len(conventional)}
    save_json(Path("outputs")/"baseline.json",out)
    print(out)
if __name__=="__main__": main()
