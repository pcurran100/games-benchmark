"""Read members of a remote zip over HTTP range requests."""
import io,sys,time,zipfile,urllib.request
class R(io.RawIOBase):
    def __init__(s,url,block=8<<20):
        s.url=url;s.pos=0;s.block=block;s.buf=b"";s.bs=0;s.loc=None;s.size=None
        s._get(0,1)
    def _get(s,a,b):
        for t in range(8):
            try:
                req=urllib.request.Request(s.loc or s.url,headers={"Range":f"bytes={a}-{b-1}"})
                with urllib.request.urlopen(req,timeout=90) as r:
                    if r.status!=206: raise IOError(r.status)
                    s.loc=r.geturl(); s.size=int(r.headers["Content-Range"].split("/")[1]); return r.read()
            except Exception as e:
                print("retry",t,repr(e)[:150],file=sys.stderr,flush=True); s.loc=None; time.sleep(2**t)
        raise IOError("failed")
    def seekable(s):return True
    def readable(s):return True
    def tell(s):return s.pos
    def seek(s,o,w=0):
        s.pos=o if w==0 else s.pos+o if w==1 else s.size+o; return s.pos
    def readinto(s,b):
        if s.pos>=s.size:return 0
        if not(s.bs<=s.pos<s.bs+len(s.buf)):
            s.bs=s.pos; s.buf=s._get(s.pos,min(s.size,s.pos+s.block))
        k=s.buf[s.pos-s.bs:s.pos-s.bs+len(b)]; b[:len(k)]=k; s.pos+=len(k); return len(k)
def open_zip(slug,block=8<<20):
    raw=R("https://www.kaggle.com/api/v1/datasets/download/"+slug,block)
    z=zipfile.ZipFile(io.BufferedReader(raw,1<<20)); z.remote=raw; return z
if __name__=="__main__":
    z=open_zip("kaggle/meta-kaggle",1<<20); print(z.remote.size)
    for i in z.infolist(): print(i.filename,i.file_size//10**6,i.compress_size//10**6)
