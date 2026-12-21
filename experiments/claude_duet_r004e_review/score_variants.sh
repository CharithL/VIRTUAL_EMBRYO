#!/bin/bash
# Commit any finished variant locks, push, then score variants whose lock is on GitHub.
export W=/home/claude/r004e_work PYTHONPATH=/home/claude/virtual_embryo/experiments/r004b_spatial:/home/claude/virtual_embryo/experiments/r004c_rollout:/home/claude/virtual_embryo/experiments/r004d_drift OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 NUMEXPR_NUM_THREADS=1
R=/home/claude/virtual_embryo; D=experiments/claude_duet_r004e_review/locks
mkdir -p $R/$D $W/remote
for v in $W/seeds/s* $W/epochs8; do
  [ -f $v/LOCK.json ] || continue; name=$(basename $v)
  cp $v/LOCK.json $R/$D/LOCK_$name.json
done
cd $R && git add $D && git -c user.name="Claude Duet" -c user.email="noreply@anthropic.com" commit -q -m "Lock Claude Duet R004E sensitivity forecasts before scoring

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>" && git -c push.negotiate=true push -q 2>&1 | grep -iv moved | grep -v location
for v in $W/seeds/s* $W/epochs8; do
  [ -f $v/LOCK.json ] || continue; name=$(basename $v)
  [ -d $v/results ] && continue
  gh api "repos/CharithL/VIRTUAL_EMBRYO/contents/$D/LOCK_$name.json?ref=claude-duet" -H "Accept: application/vnd.github.raw" > $W/remote/LOCK_$name.json
  cmp -s $W/remote/LOCK_$name.json $v/LOCK.json || { echo "remote mismatch $name"; continue; }
  /home/claude/venv312/bin/python $R/experiments/claude_duet_r004e_review/run.py $R/experiments/r004e_architectures study_e.py score $W/input $v $W/r004d --remote $W/remote/LOCK_$name.json --workers 2 > $v.score.log 2>&1 && echo "scored $name"
done
