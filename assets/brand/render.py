from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import os, json, hashlib
root=Path(__file__).parent
fonts=Path(os.environ["WINDIR"])/"Fonts"
def font(size,weight="regular"):
    return ImageFont.truetype(str(fonts/{"regular":"segoeui.ttf","bold":"segoeuib.ttf","semi":"seguisb.ttf","mono":"consola.ttf"}[weight]),size)
P=[
("bassemzouari","Bassem Zouari","Software & systems engineering","Computer science · TU Darmstadt","portfolio","#7dd3fc","profile"),
("AI-First-Filesystem","AI-First Filesystem","Know the workspace before acting.","Python / Git / Windows","workspace discovery","#5eead4","tree"),
("ExtensionOps-Public","ExtensionOps","Verified extension deployment.","Python / Chromium / Windows","deployment reliability","#93c5fd","deploy"),
("ChatArchive","ChatArchive","Preserve evidence. Build local archives.","TypeScript / Node.js","offline data processing","#c4b5fd","archive"),
("ConversationRelay","Conversation Relay","Bounded conversation continuation.","JavaScript / Chromium","automation control","#fcd34d","relay"),
]
def rgb(s):return tuple(bytes.fromhex(s.lstrip("#")))
bg="#101827"; panel="#172338"; ink="#f4f7fb"; sub="#b7c8db"; muted="#7388a2"; border="#30445b"
def make(p):
    repo,name,desc,stack,domain,accent,kind=p
    im=Image.new("RGB",(1280,640),bg); d=ImageDraw.Draw(im)
    # Framing grid and accent line.
    d.rounded_rectangle((38,38,1242,602),radius=24,outline=border,width=2)
    d.rectangle((39,64,45,576),fill=accent)
    for x in range(844,1211,40):
        d.line((x,85,x,552),fill="#182438",width=1)
    for y in range(85,553,40):
        d.line((844,y,1204,y),fill="#182438",width=1)
    d.text((78,80),"BASSEM ZOUARI  /  ENGINEERING",font=font(22,"semi"),fill=muted)
    d.text((78,159),domain.upper(),font=font(23,"semi"),fill=accent)
    size=65
    while d.textlength(name,font=font(size,"bold"))>735:size-=1
    d.text((75,201),name,font=font(size,"bold"),fill=ink)
    fs=34
    while d.textlength(desc,font=font(fs))>725:fs-=1
    d.text((79,303),desc,font=font(fs),fill=sub)
    d.line((79,382,790,382),fill=border,width=2)
    d.text((79,409),stack,font=font(25,"mono"),fill=sub)
    d.text((79,530),"github.com/bassemzouari",font=font(23),fill=muted)
    d.text((79,480),"SELECTED WORK" if kind=="profile" else "DEVELOPMENT PREVIEW  /  MIT",font=font(20,"semi"),fill=accent)
    # A schematic, not a product screenshot.
    def node(x,y,w,h,label,active=False):
        d.rounded_rectangle((x,y,x+w,y+h),radius=12,fill=panel,outline=accent if active else border,width=2)
        f=font(20,"mono")
        d.text((x+w/2,y+h/2),label,font=f,fill=ink if active else sub,anchor="mm")
    def line(points):
        d.line(points,fill=accent,width=3,joint="curve")
    if kind=="tree":
        line([(1020,189),(1020,235),(925,235),(925,265)])
        line([(1020,235),(1115,235),(1115,265)])
        line([(925,329),(925,380),(1020,380),(1020,410)])
        line([(1115,329),(1115,380),(1020,380)])
        node(927,125,186,64,"project",True); node(852,265,146,64,"main");node(1042,265,146,64,"worktree");node(927,410,186,64,"context",True)
    elif kind=="deploy":
        line([(1020,189),(1020,220),(1020,260)])
        line([(1020,324),(1020,360),(925,360),(925,410)])
        line([(1020,360),(1115,360),(1115,410)])
        node(927,125,186,64,"stage");node(927,260,186,64,"verify",True);node(852,410,146,64,"commit",True);node(1042,410,146,64,"restore")
    elif kind=="archive":
        line([(1020,189),(1020,260)])
        line([(1020,324),(1020,410)])
        node(927,125,186,64,"source");node(927,260,186,64,"evidence",True);node(927,410,186,64,"indexes")
    elif kind=="relay":
        line([(1020,189),(1020,260)])
        line([(1020,324),(1020,360),(925,360),(925,410)])
        line([(1020,360),(1115,360),(1115,410)])
        node(927,125,186,64,"observe");node(927,260,186,64,"evaluate",True);node(852,410,146,64,"continue",True);node(1042,410,146,64,"pause")
    else:
        line([(1020,189),(1020,235),(925,235),(925,265)])
        line([(1020,235),(1115,235),(1115,265)])
        line([(925,329),(925,380),(1020,380),(1020,410)])
        line([(1115,329),(1115,380),(1020,380)])
        node(927,125,186,64,"systems",True);node(852,265,146,64,"design");node(1042,265,146,64,"build");node(927,410,186,64,"verify",True)
    out=root/(repo+".png")
    im.save(out,optimize=True)
    with Image.open(out) as check:
        assert check.size==(1280,640) and check.mode=="RGB"
        check.verify()
    assert out.stat().st_size<1_000_000
    return {"repo":repo,"file":out.name,"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest()}

def make_banner():
    im=Image.new("RGB",(1280,260),bg); d=ImageDraw.Draw(im)
    d.rounded_rectangle((12,12,1267,247),radius=18,outline=border,width=2)
    d.rectangle((13,32,19,228),fill="#7dd3fc")
    d.text((54,46),"BASSEM ZOUARI",font=font(23,"semi"),fill="#7dd3fc")
    d.text((50,85),"Design. Build. Verify.",font=font(61,"bold"),fill=ink)
    d.text((54,176),"Developer tooling / Reliable software / Computer science",font=font(26),fill=sub)
    for x in range(865,1238,40):
        d.line((x,33,x,227),fill="#182438")
    for y in range(33,228,40):
        d.line((865,y,1238,y),fill="#182438")
    centers=[(916,130),(1051,130),(1186,130)]
    d.line(centers,fill="#7dd3fc",width=3)
    for i,(x,y) in enumerate(centers):
        d.rounded_rectangle((x-46,y-32,x+46,y+32),radius=9,fill=panel,outline="#7dd3fc" if i==1 else border,width=2)
        d.text((x,y),["design","build","verify"][i],font=font(18,"mono"),fill=ink,anchor="mm")
    out=root/"profile-banner.png"
    im.save(out,optimize=True)
    with Image.open(out) as check:
        assert check.size==(1280,260) and check.mode=="RGB"
        check.verify()
    return {"repo":"bassemzouari","file":out.name,"bytes":out.stat().st_size,"sha256":hashlib.sha256(out.read_bytes()).hexdigest()}
records=[make(p) for p in P]+[make_banner()]
(root/"manifest.json").write_text(json.dumps(records,indent=2)+"\n",encoding="utf-8",newline="\n")
print(json.dumps(records,indent=2))
