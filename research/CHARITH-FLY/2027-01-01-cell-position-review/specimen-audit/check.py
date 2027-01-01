import pandas as pd,numpy as np,glob,os,re,hashlib,base64
for f in sorted(glob.glob('ZSNS00?_tracks.csv'),reverse=True):
 h=open(f+'.h').read(); assert os.stat(f).st_size==int(re.search('content-length: (\\d+)',h)[1])
 md=hashlib.file_digest(open(f,'rb'),'md5');m=re.search('md5chksum: (.*)',h)
 if m:assert md.digest()==base64.b64decode(m[1])
 d=pd.read_csv(f,dtype={k:'int32' for k in ['track_id','t','id','parent_track_id','parent_id']})
 d.sort_values(['track_id','t'],inplace=True,ignore_index=True)
 a=d.track_id.values;t=d.t.values;p=d.parent_track_id.values
 start=np.r_[0,np.where(a[1:]!=a[:-1])[0]+1];end=np.r_[start[1:]-1,len(a)-1]
 same=a[1:]==a[:-1];dt=np.diff(t)
 u=a[start];idx=np.searchsorted(u,p[start]);ok=(idx<len(u))&(u[idx.clip(max=len(u)-1)]==p[start]);si=start[ok];ei=end[idx[ok]]
 pairs=np.where(same&(dt==1))[0]
 print(f,len(d),md.hexdigest(),bool(m),len(u),t.min(),t.max(),len(np.unique(t)),d.isna().sum().sum(),d[['x','y','z']].max().tolist(), 'dup gap adj',sum((dt==0)&same),sum((dt>1)&same),len(pairs),'parent',len(si),sum(t[si]-t[ei]==1),'parent changes',sum(same&(np.diff(p)!=0)),flush=True)
 if 'id' in d:
  b=d.id.values;c=d.parent_id.values;print('exact edges',sum(b[pairs]==c[pairs+1]),sum((b[ei]==c[si])&(t[si]-t[ei]==1)), 'iddup',d.id.duplicated().sum(),flush=True)
 for k in [10,30]:
  j=np.searchsorted(a.astype('int64')*100000+t,a.astype('int64')*100000+t+k).clip(max=len(a)-1)
  i=np.where((a==a[j])&(t[j]==t+k))[0]; print(k,len(i),len(np.unique(a[i])),flush=True)
  if k==30:
   r=i[np.linspace(0,len(i)-1,100,dtype=int)];pd.concat([d.iloc[r].reset_index(drop=True),d.iloc[j[r]].reset_index(drop=True).add_suffix('_later')],axis=1).to_csv('out/'+f[:7]+'_example.csv',index=False)
 del d,a,t,p,j,pairs
