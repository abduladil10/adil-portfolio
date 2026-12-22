"""Crop regions out of the original Framer section art (800px preview coordinates, art is 3.5x)."""
import json,os,subprocess,sys
EX='/private/tmp/claude-501/s/507895966436/scratchpad/extract/'
SRC='/Users/adil/adil-portfolio-site/framerusercontent.com/images/'
def files(project):
    d=json.load(open(EX+project+'.json'))
    imgs=sorted(d['imgs'],key=lambda i:(i['r'][1],i['r'][0]))
    out={}
    for k,i in enumerate(imgs):
        name=[f for f in os.listdir(SRC) if f.startswith(i['src'][:24])][0]
        p=SRC+name
        w=int(subprocess.run(['sips','-g','pixelWidth',p],capture_output=True,text=True).stdout.split()[-1])
        out[k]=(p,w)
    return out
def crop(project,k,box,name,fmt='jpeg',q=82,maxw=None,F=None):
    F=F or files(project)
    path,natw=F[k]
    s=natw/800.0
    x0,y0,x1,y1=box
    X,Y,W,H=round(x0*s),round(y0*s),round((x1-x0)*s),round((y1-y0)*s)
    outdir=f'/Users/adil/adil-portfolio-site/assets/img/{project}/'
    os.makedirs(outdir,exist_ok=True)
    ext='jpg' if fmt=='jpeg' else 'png'
    out=outdir+name+'.'+ext
    tmp=outdir+'_t.png'
    subprocess.run(['sips','-c',str(H),str(W),'--cropOffset',str(Y),str(X),path,'--out',tmp],capture_output=True,check=True)
    args=['sips','-s','format',fmt]
    if fmt=='jpeg': args+=['-s','formatOptions',str(q)]
    if maxw: args+=['--resampleWidth',str(min(maxw,W))]
    subprocess.run(args+[tmp,'--out',out],capture_output=True,check=True)
    os.remove(tmp)
    return out,os.path.getsize(out)//1024
