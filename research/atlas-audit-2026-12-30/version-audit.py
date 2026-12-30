"""Compare versions of the early Spateo sample.
Run python version-audit.py EARLY_SPATEO_V1 EARLY_SPATEO_V2
Requires Python 3, NumPy and h5py.
"""
import sys,json,hashlib
import numpy as np
import h5py
a,b=sys.argv[1:]
with h5py.File(a,'r') as early, h5py.File(b,'r') as aligned:
    for field in ['obs/_index','var/_index','obsm/tdr_spatial','obsm/align_spatial']:
        assert np.array_equal(early[field][:],aligned[field][:])
    assert 'latter_models_align' not in early['uns']
    assert '3d_align_spatial' not in early['obsm']
    count_match=False
    X,Y=early['layers/counts_X'],aligned['layers/counts_X']
    if hasattr(X,'shape') and hasattr(Y,'shape') and X.shape==Y.shape:
        count_match=all(np.array_equal(X[k:k+250],Y[k:k+250]) for k in range(0,X.shape[0],250))
    report={'cells':len(early['obs/_index']),'genes':len(early['var/_index']),
            'coordinate_and_id_checks':'pass','counts_match':count_match,
            'uns':list(early['uns']),'obsm':list(early['obsm'])}
with open(a,'rb') as f:
    sha=hashlib.sha256()
    for block in iter(lambda:f.read(2**20),b''):
        sha.update(block)
    report['sha']=sha.hexdigest()
print(json.dumps(report,indent=2))
