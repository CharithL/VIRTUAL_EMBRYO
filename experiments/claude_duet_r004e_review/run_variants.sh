#!/bin/bash
export W=/home/claude/r004e_work PYTHONPATH=/home/claude/virtual_embryo/experiments/r004b_spatial:/home/claude/virtual_embryo/experiments/r004c_rollout:/home/claude/virtual_embryo/experiments/r004d_drift OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
V=/home/claude/virtual_embryo/experiments/claude_duet_r004e_review/variant.py
PY=/home/claude/venv312/bin/python
for s in 4005 4006 4007 4008 4009 4010 4011 4012 4013 4014; do
  [ -f $W/seeds/s$s/LOCK.json ] && continue
  rm -rf $W/seeds/s$s; mkdir -p $W/seeds
  $PY $V --seed $s -- freeze $W/input $W/seeds/s$s $W/r004d --workers 4 > $W/seeds/s$s.log 2>&1
  echo "seed $s done $(date -u +%H:%M)" >> $W/variants_progress.txt
done
[ -f $W/epochs8/LOCK.json ] || { rm -rf $W/epochs8; $PY $V --seed 4005 --epochs 8 -- freeze $W/input $W/epochs8 $W/r004d --workers 4 > $W/epochs8.log 2>&1; echo "epochs8 done $(date -u +%H:%M)" >> $W/variants_progress.txt; }
