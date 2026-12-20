"""D191. Consume the completed lift archive. Use --replay for D187 only."""
import argparse
import shutil
from time import monotonic

from archive191 import DEST, N, OLD, load, preliminary
from matrix191 import checked_pair
from pencil191 import run as quotient
from recognize191 import early, scan
from trace187 import save_once
from verify191 import verify, local_type


def run(n):
    start = monotonic()
    if shutil.disk_usage(DEST).free<4*2**30:
        raise RuntimeError("Insufficient free space for the offline analysis")
    values,source = load(n)
    print("All 3855 records checked at",n,"digits. Computing direct norms.",flush=True)
    report = preliminary(values,n,source)
    cubes = early(report)
    if n==N:
        save_once(DEST/"local257.json",report)
        save_once(DEST/"cubes.json",cubes)
    print("Recognized point and line cubes",bool(cubes["point_cube"]),bool(cubes["line_cube"]),flush=True)
    pair,info = checked_pair(values,report,DEST/"backup")
    summary,pairs = scan(pair,n)
    print("Recognized by degree",summary["recognized"],"out of",summary["counts"],flush=True)
    result = dict(matrices=info,recognition=summary,cubes=cubes,local_type=local_type())
    if n==OLD:
        assert not cubes["point_cube"] and not cubes["line_cube"]
        assert summary["recognized"]==[1,2,257,0,0,0] and pairs is None
        save_once(DEST/"replay213.json",result)
    else:
        assert n==N
        save_once(DEST/"recognition.json",result)
        if pairs is None:
            print("Incomplete reconstruction. See recognition.json for failures. No exact polynomial.",flush=True)
            return False
        assert cubes["line_cube"] is not None
        quotient(pairs,summary["scale"],report,DEST)
        verify()
    print("Finished in",round(monotonic()-start,1),"seconds.",flush=True)
    return True


if __name__=="__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    ap = argparse.ArgumentParser()
    ap.add_argument("--replay",action="store_true",help="use only the completed D187 archive")
    if not run(OLD if ap.parse_args().replay else N):
        raise SystemExit(2)
