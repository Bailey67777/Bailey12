# Plain one-page A4 session log, black ink, grid table
import html, sys
OUT = sys.argv[1]; NUM = sys.argv[2] if len(sys.argv) > 2 else "1"
W = [(1,"Rooted calf raise","2 × 12, slow","Whole ball of foot, inner ankle bones high"),
 (2,"Pogo hops","3 × 20","Off the mat, on the grass. Stiff ankles, springy"),
 (3,"Squat to hinge","6 slow","Deep squat, then hips back into a hinge"),
 (4,"Cat and cow","8 slow","One vertebra at a time"),
 (5,"Floor posture lie","10 breaths","Knees bent, hoodie under head, back lengthens"),
 (6,"Scap push-ups","2 × 10","Arms straight, let chest sink, then push the mat away")]
S = [(7,"Push-ups",3,"Straight body, chest to a fist off the mat"),
 (8,"Reverse snow angels",3,"Face down, arms off the mat, sweep hips to overhead, slow"),
 (9,"Pike push-ups",3,"Hips high, head down between hands, elbows back"),
 (10,"Prone lat pull",3,"Face down, arms overhead, pull elbows to ribs, hold 2 s"),
 (11,"Split squat, each leg",3,"Back knee straight down to nearly the mat"),
 (12,"One-leg RDL, each leg",2,"Hinge slowly, 3 s down, back long, hips level"),
 (13,"Prone Y-T raise",2,"Face down, thumbs up, lift arms into Y then T, hold 2 s"),
 (14,"Hoodie curl hold",2,"Sit, hoodie round feet, curl hard to 90°, hold 15 s"),
 (15,"Close-grip push-ups",2,"Hands close, elbows brush your sides")]
D = [(16,"Superman","2 × 10","Lift arms, chest and legs, hold 1 breath"),
 (17,"Plank","2 × 5 breaths","Straight line, glutes squeezed"),
 (18,"Neck push","5 each way","Push into your hand, head doesn't move"),
 (19,"Child's pose breathing","10 breaths","In through the nose, out for longer")]
def name(n, nm, cue): return f'<td class="n">{n}</td><td class="nm"><b>{html.escape(nm)}</b><br><small>{html.escape(cue)}</small></td>'
def tick(n,nm,do,cue): return f'<tr>{name(n,nm,cue)}<td class="do">{html.escape(do)}</td><td class="c tickc"><span class="sq"></span></td><td class="c x"></td><td class="c x"></td></tr>'
def sets(n,nm,k,cue): return f'<tr>{name(n,nm,cue)}<td class="do">{k} sets</td>' + "".join('<td class="c"></td>' if i<k else '<td class="c x"></td>' for i in range(3)) + '</tr>'
def sec(t): return f'<tr class="sec"><td colspan="6">{t}</td></tr>'
rows = (sec("Warm-up") + "".join(tick(*r) for r in W)
 + sec("Strength: stop each set with about 2 reps left, write the reps in the box") + "".join(sets(*r) for r in S)
 + sec("Wind-down") + "".join(tick(*r) for r in D))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Session {NUM}</title><style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: "Liberation Sans", Arial, sans-serif; color: #000; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 210mm; height: 297mm; padding: 12mm 13mm 18mm; display: flex; flex-direction: column; }}
.top {{ display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 5mm; }}
h1 {{ font-size: 26pt; font-weight: bold; border-left: 3mm solid #1e5a3a; padding-left: 3mm; line-height: 1; }}
.meta {{ font-size: 10.5pt; line-height: 1; row-gap: 2mm; }}
.meta b {{ font-weight: normal; padding-bottom: 1.6mm; }}
.meta {{ display: grid; grid-template-columns: auto 38mm; column-gap: 2mm; align-items: end; }}
.meta span {{ border-bottom: .7pt solid #000; height: 5mm; margin-bottom: 1.6mm; }}
table {{ width: 100%; border-collapse: collapse; flex: 1; }}
td, th {{ border: .7pt solid #1b1b1b; padding: .8mm 2mm; vertical-align: middle; }}
th {{ font-size: 9pt; font-weight: bold; text-align: center; background: #dcebe1; color: #1e5a3a; }}
th.l {{ text-align: left; }}
.n {{ width: 8mm; text-align: center; font-weight: bold; font-size: 11pt; color: #1e5a3a; }}
.nm b {{ font-size: 11pt; }}
.nm small {{ font-size: 8pt; color: #444; }}
.do {{ width: 24mm; font-size: 9.5pt; }}
.c {{ width: 16mm; }}
.x {{ background: #eef5f0; }}
.tickc {{ text-align: center; }}
.sq {{ display: inline-block; width: 4.5mm; height: 4.5mm; border: .9pt solid #1e5a3a; }}
.sec td {{ background: #1e5a3a; color: #fff; font-weight: bold; font-size: 9.5pt; padding: 1.3mm 2mm; }}
</style></head><body><div class="page">
<div class="top"><h1>Session {NUM}</h1>
<div class="meta"><b>Date</b><span></span><b>Start time</b><span></span><b>Finish time</b><span></span></div></div>
<table><tr><th></th><th class="l">Exercise</th><th class="l">Do</th><th>Set 1</th><th>Set 2</th><th>Set 3</th></tr>{rows}</table>
</div></body></html>'''
open(OUT,"w").write(page); print("ok")
