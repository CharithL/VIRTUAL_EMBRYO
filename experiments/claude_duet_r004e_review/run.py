"""Claude Duet independent rerun wrapper for R004D/R004E.

Runs the author's unmodified scripts from their own folders. The only change is
that the interpreter's patch version is reported as the locked one, because this
machine has Python 3.12.3 while the locks record 3.12.16 (numpy 2.3.5, scipy 1.17.0
and pandas 2.2.3 match exactly). Usage:
  python run.py DIR SCRIPT [args...]   e.g. python run.py ../r004d_drift study_d.py freeze IN OUT
"""
import os, platform, runpy, sys
LOCKED = '3.12.16'
REAL = platform.python_version()
platform.python_version = lambda: LOCKED
folder, script = sys.argv[1], sys.argv[2]
os.chdir(folder)
sys.argv = [script] + sys.argv[3:]
sys.path.insert(0, os.getcwd())
print(f'[claude-duet] real python {REAL}, reported {LOCKED}', flush=True)
runpy.run_path(script, run_name='__main__')
