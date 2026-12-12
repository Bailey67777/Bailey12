import subprocess, json, os, sys, urllib.request
from PIL import Image, ImageDraw
Q = {
 1:"single leg calf raise how to barefoot", 2:"pogo hops exercise how to", 3:"squat to hinge flow bodyweight",
 4:"cat cow exercise how to", 5:"alexander technique semi supine constructive rest", 6:"band pull apart how to",
 7:"how to do a push up correctly", 8:"seated resistance band row how to", 9:"resistance band overhead press standing how to",
 10:"how to do a pull up proper form", 11:"bodyweight split squat how to", 12:"single leg romanian deadlift resistance band",
 13:"resistance band lateral raise how to", 14:"resistance band bicep curl how to", 15:"close grip push up how to",
 16:"superman exercise how to", 17:"forearm plank how to proper form", 18:"isometric neck exercise with hands", 19:"child's pose exercise how to"}
only = [int(x) for x in sys.argv[1:]] or list(Q)
res = json.load(open("cands.json")) if os.path.exists("cands.json") else {}
for n in only:
    out = subprocess.run(["python3","-m","yt_dlp","--flat-playlist","--print","%(id)s\t%(title)s\t%(duration)s\t%(channel)s",f"ytsearch10:{Q[n]}"],capture_output=True,text=True,timeout=120).stdout
    c=[]
    for line in out.strip().splitlines():
        p=line.split("\t")
        if len(p)<4: continue
        try: d=float(p[2])
        except: continue
        if 12<=d<=240: c.append({"id":p[0],"title":p[1],"dur":d,"ch":p[3]})
    c=c[:4]; res[str(n)]=c
    for v in c:
        for f in ["hq1","hq2","hq3","hqdefault"]:
            fn=f"{v['id']}_{f}.jpg"
            if not os.path.exists(fn):
                try: urllib.request.urlretrieve(f"https://i.ytimg.com/vi/{v['id']}/{f}.jpg",fn)
                except Exception as e: print("fail",fn,e)
    W,H=200,150
    sheet=Image.new("RGB",(W*4,(H+18)*max(1,len(c))),"white");d=ImageDraw.Draw(sheet)
    for r,v in enumerate(c):
        d.text((3,r*(H+18)+3),f"{n}.{r} {v['title'][:70]} | {v['ch'][:25]} | {int(v['dur'])}s",fill="red")
        for k,f in enumerate(["hq1","hq2","hq3","hqdefault"]):
            fn=f"{v['id']}_{f}.jpg"
            if os.path.exists(fn): sheet.paste(Image.open(fn).convert("RGB").resize((W,H)),(k*W,r*(H+18)+18))
    sheet.save(f"c{n}.jpg",quality=75)
    print(n,[ (v['id'],v['title'][:40],int(v['dur'])) for v in c])
json.dump(res,open("cands.json","w"),indent=1)
