"""Orchestrate four related benchmarks, preserving experimental units."""
import os
for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'):
    os.environ[k]='1'
import argparse
from pathlib import Path
import sys
import csv
import json
ROOT=Path(__file__).resolve().parent
sys.path.extend([str(ROOT.parent),str(ROOT.parent/'v02')])
import measurements
import forecast
import four_future
import predictions as pred
import development as dev
import activity as act


def save(path,rows):
    with path.open('w',newline='') as handle:
        w=csv.DictWriter(handle,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def write(path,value):
    path.write_text(json.dumps(value,indent=2,allow_nan=False)+'\n')


def load(fetch=False):
    paths=measurements.verified(fetch)
    folder=paths['spikes.mat'].parent
    forecast.load_tracks(folder,fetch)
    return four_future.histories(),pred.calcium(folder,fetch),list(measurements.recording(paths))


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--inputs-only',action='store_true')
    parser.add_argument('--out',type=Path,default=ROOT/'results')
    args=parser.parse_args()
    hist,calcium,records=load(args.fetch)
    if args.inputs_only:
        return
    out=args.out
    out.mkdir(exist_ok=True,parents=True)
    data=dev.stages()
    stages,stage_scores=dev.evaluate(data)
    sensitivity=dev.sensitivity(data)
    save(out/'stage_predictions.csv',stages)
    tracks,radius=pred.anatomy(hist)
    save(out/'growth_predictions.csv',tracks)
    regions,roi=pred.calcium_scores(*calcium)
    save(out/'calcium_errors.csv',regions)
    windows,per_quad,params,signals=act.experiments(records)
    save(out/'simulated_windows.csv',windows)
    save(out/'electrode_scores.csv',per_quad)
    write(out/'transition_models.json',params)
    result=dict(stage_mae=stage_scores,perturbation=sensitivity,radius_mae=radius,
                calcium=roi,activity=signals)
    write(out/'summary.json',result)
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=='__main__':
    main()
