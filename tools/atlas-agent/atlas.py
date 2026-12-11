#!/usr/bin/env python3
"""Deterministic OnlyCrops atlas automation. Requires Pillow."""
import argparse, copy, json, math, sys, zipfile
from pathlib import Path
from PIL import Image

def load(p): return json.loads(Path(p).read_text())
def save(p,d): Path(p).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
def rect(x,y,w,h): return dict(x=x,y=y,w=w,h=h)
def entries(d):
 f=d['frames']; return list(f.items()) if isinstance(f,dict) else [(v['filename'],{k:x for k,x in v.items() if k!='filename'}) for v in f]
def overlap(a,b):
 return a[0]<b[2] and b[0]<a[2] and a[1]<b[3] and b[1]<a[3]
def box(r): return r['x'],r['y'],r['x']+r['w'],r['y']+r['h']
def valid(im,d):
 seen=set(); prior=[]
 for n,f in entries(d):
  if n in seen: raise ValueError(f'Duplicate key: {n}')
  seen.add(n); r=f['frame']; b=box(r)
  if any(type(r[k]) is not int for k in ('x','y','w','h')) or min(r['w'],r['h'])<=0 or b[0]<0 or b[1]<0 or b[2]>im.width or b[3]>im.height: raise ValueError(f'Invalid bounds: {n}')
  if f.get('rotated'): raise ValueError(f'Rotated frames unsupported: {n}')
  for other,ob in prior:
   if overlap(b,ob): raise ValueError(f'Overlap: {n} / {other}')
  prior.append((n,b))
  ss=f.get('sourceSize'); sr=f.get('spriteSourceSize')
  if ss and sr and (sr['w']!=r['w'] or sr['h']!=r['h'] or sr['x']<0 or sr['y']<0 or sr['x']+sr['w']>ss['w'] or sr['y']+sr['h']>ss['h']): raise ValueError(f'Invalid trim metadata: {n}')
 sz=d.get('meta',{}).get('size')
 if sz and (sz['w'],sz['h'])!=im.size: raise ValueError('Atlas metadata size mismatch')
 return len(seen)
def read_atlas(p):
 p=Path(p); d=load(p); im=Image.open(p.parent/d['meta']['image']).convert('RGBA'); valid(im,d)
 return [(n,im.crop(box(f['frame'])),copy.deepcopy(f)) for n,f in entries(d)]
def new_frame(im):
 w,h=im.size
 return dict(rotated=False,trimmed=False,spriteSourceSize=rect(0,0,w,h),sourceSize=dict(w=w,h=h),pivot=dict(x=.5,y=1),onlycrops=dict(footprint=dict(w=1,h=1),category='other',variant=''))
def trim(im,f):
 if f.get('onlycrops',{}).get('nineSlice'): return im,f
 b=im.getchannel('A').getbbox()
 if not b: raise ValueError('Cannot trim empty sprite')
 old=f.get('spriteSourceSize',rect(0,0,*im.size)); f.setdefault('sourceSize',dict(w=im.width,h=im.height)); im=im.crop(b)
 f['spriteSourceSize']=rect(old['x']+b[0],old['y']+b[1],*im.size)
 f['trimmed']=f['spriteSourceSize']!=rect(0,0,f['sourceSize']['w'],f['sourceSize']['h'])
 return im,f

def layout(items,W,H,p):
 free=[(0,0,W,H)]; placed=[]
 for n,im,f in items:
  w,h=im.width+2*p,im.height+2*p
  candidates=[(min(r[2]-r[0]-w,r[3]-r[1]-h),max(r[2]-r[0]-w,r[3]-r[1]-h),r[1],r[0]) for r in free if r[2]-r[0]>=w and r[3]-r[1]>=h]
  if not candidates: return None
  _,_,y,x=min(candidates); b=(x,y,x+w,y+h); placed.append((n,im,f,x+p,y+p)); nextfree=[]
  for a in free:
   if not overlap(a,b): nextfree.append(a); continue
   ax,ay,ar,ab=a; bx,by,br,bb=b
   for c in [(ax,ay,bx,ab),(br,ay,ar,ab),(ax,ay,ar,by),(ax,bb,ar,ab)]:
    if c[2]>c[0] and c[3]>c[1] and c[0]>=ax and c[1]>=ay and c[2]<=ar and c[3]<=ab: nextfree.append(c)
  unique=list(dict.fromkeys(nextfree)); free=[a for a in unique if not any(a!=b and b[0]<=a[0] and b[1]<=a[1] and b[2]>=a[2] and b[3]>=a[3] for b in unique)]
 return placed

def pack(a):
 items=[]
 for p in a.atlas: items.extend(read_atlas(p))
 for p in a.images:
  p=Path(p); im=Image.open(p).convert('RGBA'); items.append((p.stem,im,new_frame(im)))
 names=[n for n,_,_ in items]
 if len(set(names))!=len(names): raise ValueError('Duplicate names in inputs; resolve explicitly')
 if a.keep:
  keep=load(a.keep)
  if not isinstance(keep,list) or not all(isinstance(n,str) for n in keep): raise ValueError('Keep list must be a JSON string array')
  missing=set(keep)-set(names)
  if missing: raise ValueError(f'Keep-list names missing from input: {sorted(missing)}')
  items=[v for v in items if v[0] in set(keep)]
 if a.trim: items=[(n,*trim(im,f)) for n,im,f in items]
 if not items: raise ValueError('No sprites')
 items.sort(key=lambda t:(-max(t[1].size),-t[1].width*t[1].height,t[0]))
 if a.padding<0 or a.extrude<0 or a.max_size<1: raise ValueError('Invalid size/padding')
 p=a.padding+a.extrude
 powers=[2**i for i in range(int(math.log2(a.max_size))+1)]
 candidates=sorted(((w,h) for w in powers for h in powers),key=lambda s:(s[0]*s[1],max(s),s[0]))
 area=sum((im.width+2*p)*(im.height+2*p) for _,im,_ in items)
 for W,H in candidates:
  if W*H<area: continue
  placed=layout(items,W,H,p)
  if placed is not None: break
 else: raise ValueError('Cannot fit sprites into max texture size')
 out=Path(a.out); out.parent.mkdir(parents=True,exist_ok=True)
 if any(out.with_suffix(ext).exists() for ext in ('.png','.json','.zip')): raise ValueError('Output exists; choose a fresh output prefix')
 atlas=Image.new('RGBA',(W,H)); frames={}
 for n,im,f,x,y in placed:
  atlas.paste(im,(x,y)); w,h=im.size; e=a.extrude
  if e:
   for b,dest,size in [((0,0,w,1),(x,y-e),(w,e)),((0,h-1,w,h),(x,y+h),(w,e)),((0,0,1,h),(x-e,y),(e,h)),((w-1,0,w,h),(x+w,y),(e,h)),((0,0,1,1),(x-e,y-e),(e,e)),((w-1,0,w,1),(x+w,y-e),(e,e)),((0,h-1,1,h),(x-e,y+h),(e,e)),((w-1,h-1,w,h),(x+w,y+h),(e,e))]: atlas.paste(im.crop(b).resize(size,Image.Resampling.NEAREST),dest)
  f.update(frame=rect(x,y,w,h),rotated=False); frames[n]=f
 d=dict(frames=frames,meta=dict(app='OnlyCrops Atlas Agent',version='1.0',image=out.with_suffix('.png').name,format='RGBA8888',size=dict(w=W,h=H),scale='1',padding=a.padding,extrude=a.extrude))
 valid(atlas,d); atlas.save(out.with_suffix('.png')); save(out.with_suffix('.json'),d)
 with zipfile.ZipFile(out.with_suffix('.zip'),'w',zipfile.ZIP_DEFLATED) as z:
  for ext in ('.png','.json'): q=out.with_suffix(ext); z.write(q,q.name)
 print(json.dumps(dict(status='PASS',frames=len(frames),size=[W,H],excluded=sorted(set(names)-set(frames)),occupancy=round(sum(im.width*im.height for _,im,_ in items)/(W*H),4))))

def slice_grid(a):
 im=Image.open(a.image).convert('RGBA'); w,h=a.width,a.height
 if min(w,h)<1 or im.width%w or im.height%h: raise ValueError('Image must divide exactly into grid cells')
 out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
 targets=[]
 for y in range(0,im.height,h):
  for x in range(0,im.width,w):
   cell=im.crop((x,y,x+w,y+h)); name=f'{a.prefix}_{y//h:02d}_{x//w:02d}.png'
   if cell.getchannel('A').getbbox(): targets.append((out/name,cell))
 if any(p.exists() for p,_ in targets): raise ValueError('Output exists')
 for p,cell in targets: cell.save(p)
 print(json.dumps(dict(status='PASS',sprites=len(targets))))

def audit(a):
 p=Path(a.atlas); d=load(p); im=Image.open(p.parent/d['meta']['image']); count=valid(im,d); names={n for n,_ in entries(d)}
 report=dict(status='PASS',frames=count,size=im.size)
 if a.keep:
  keep=set(load(a.keep)); report.update(missing=sorted(keep-names),extra=sorted(names-keep)); report['status']='FAIL' if keep-names or names-keep else 'PASS'
 print(json.dumps(report)); return 1 if report['status']=='FAIL' else 0

def main():
 p=argparse.ArgumentParser(description=__doc__); sub=p.add_subparsers(dest='cmd',required=True)
 s=sub.add_parser('pack'); s.add_argument('--atlas',action='append',default=[]); s.add_argument('--images',nargs='*',default=[]); s.add_argument('--keep'); s.add_argument('--trim',action='store_true'); s.add_argument('--max-size',type=int,default=4096); s.add_argument('--padding',type=int,default=2); s.add_argument('--extrude',type=int,default=1); s.add_argument('--out',required=True); s.set_defaults(func=pack)
 s=sub.add_parser('slice'); s.add_argument('image'); s.add_argument('--width',type=int,required=True); s.add_argument('--height',type=int,required=True); s.add_argument('--prefix',default='sprite'); s.add_argument('--out',required=True); s.set_defaults(func=slice_grid)
 s=sub.add_parser('audit'); s.add_argument('atlas'); s.add_argument('--keep'); s.set_defaults(func=audit)
 a=p.parse_args()
 try: return a.func(a) or 0
 except (ValueError,KeyError,OSError,TypeError) as e: print(json.dumps(dict(status='FAIL',error=str(e))),file=sys.stderr); return 1
if __name__=='__main__': sys.exit(main())
