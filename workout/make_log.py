# Simple one-page A4 session log: exercise list + boxes to write reps + start/finish time
import html, sys
OUT = sys.argv[1]; ACC = "#1d5fbf"
W = [  # (n, name, do, cue)
 (1,"Rooted calf raise","2 × 12 slow","Whole ball of foot, inner ankle bones high"),
 (2,"Pogo hops","3 × 20","Stiff ankles, bounce off the balls of the feet"),
 (3,"Squat to hinge","6 slow","Deep squat, then hips back into a hinge"),
 (4,"Cat and cow","8 slow","One vertebra at a time"),
 (5,"Floor posture lie","10 breaths","Knees bent, back lengthens onto the mat"),
 (6,"Band pull-apart","2 × 12","Ribs up, shoulders down. Hold last rep 5 breaths"),
]
S = [
 (7,"Push-ups",3,"Straight body, chest to a fist off the mat"),
 (8,"Band row",3,"Band round feet, hands to lower ribs"),
 (9,"Band shoulder press",3,"Stand on band, press to lockout, ribs down"),
 (10,"Pull-ups",3,"No bar: band pull-aparts, stronger band"),
 (11,"Split squat (each leg)",3,"Back knee straight down to nearly the mat"),
 (12,"One-leg RDL (each leg)",2,"Band under foot, hinge slow, back long"),
 (13,"Band lateral raise",2,"Out to shoulder height, lower slowly"),
 (14,"Band curl",2,"Elbows pinned, squeeze at the top"),
 (15,"Close-grip push-ups",2,"Hands close, elbows brush your sides"),
]
D = [
 (16,"Superman","2 × 10","Lift arms, chest and legs, hold 1 breath"),
 (17,"Plank","2 × 5 breaths","Straight line, glutes squeezed"),
 (18,"Neck push","5 each way","Push into your hand, head doesn't move"),
 (19,"Child's pose breathing","10 breaths","In through nose, out for longer"),
]
def tick_row(n,name,do,cue):
    return f'<tr class="light"><td class="n">{n}</td><td class="nm">{html.escape(name)}<span>{html.escape(cue)}</span></td><td class="do">{html.escape(do)}</td><td class="box tick" colspan="3"><i></i><em>done</em></td></tr>'
def set_row(n,name,sets,cue):
    boxes = "".join('<td class="box"><i></i></td>' if k < sets else '<td class="box off"></td>' for k in range(3))
    return f'<tr><td class="n">{n}</td><td class="nm">{html.escape(name)}<span>{html.escape(cue)}</span></td><td class="do">{sets} sets</td>{boxes}</tr>'
def head(t, note):
    return f'<tr class="sec"><td colspan="6"><b>{t}</b> {note}</td></tr>'
rows = (head("Warm-up","just do the reps, no need to push hard") + "".join(tick_row(*r) for r in W)
      + head("Strength","stop each set when you have about 2 reps left; write the reps you did in the box") + "".join(set_row(*r) for r in S)
      + head("Wind-down","slow and easy") + "".join(tick_row(*r) for r in D))
page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Session log</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: Barlow, sans-serif; color: #000; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 210mm; height: 297mm; padding: 10mm 11mm 9mm; display: flex; flex-direction: column; gap: 3.5mm; }}
.top {{ display: flex; justify-content: space-between; align-items: end; border-bottom: 2pt solid #000; padding-bottom: 2mm; }}
h1 {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 30pt; line-height: .9; }}
.top p {{ font-size: 9pt; margin-top: 1.2mm; }}
.times {{ display: grid; grid-template-columns: auto 30mm; gap: 1.6mm 2mm; align-items: end; font-family: "Barlow Condensed"; font-weight: 700; font-size: 11pt; }}
.times span {{ border-bottom: .8pt solid #000; height: 6mm; }}
table {{ width: 100%; border-collapse: collapse; }}
td {{ border-bottom: .6pt solid #bbb; vertical-align: middle; padding: 1mm 1.5mm; }}
.n {{ width: 9mm; font-family: "Barlow Condensed"; font-weight: 800; font-size: 14pt; color: {ACC}; text-align: center; }}
.nm {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 12.5pt; line-height: 1.05; }}
.nm span {{ display: block; font-family: Barlow; font-weight: 400; font-size: 7.8pt; color: #333; margin-top: .4mm; }}
.do {{ width: 25mm; font-weight: 600; font-size: 9pt; }}
.box {{ width: 17mm; text-align: center; }}
.box i {{ display: inline-block; width: 13mm; height: 7mm; border: .9pt solid #000; border-radius: 1mm; vertical-align: middle; }}
.box.off {{ background: repeating-linear-gradient(135deg, #fff 0 2mm, #eee 2mm 3mm); }}
.tick {{ text-align: left; padding-left: 3.5mm; }}
.tick i {{ width: 6mm; height: 6mm; }}
.tick em {{ font-style: normal; font-size: 8pt; color: #555; margin-left: 2mm; }}
.sec td {{ border-bottom: 1.2pt solid #000; padding: 2.2mm 1.5mm .8mm; font-size: 8.5pt; }}
.sec b {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 14.5pt; margin-right: 2mm; }}
.hdr td {{ border: none; font-family: "Barlow Condensed"; font-weight: 700; font-size: 9pt; color: {ACC}; text-align: center; padding-bottom: 0; }}
.foot {{ margin-top: auto; display: grid; grid-template-columns: 1fr 1fr; gap: 6mm; font-size: 8.6pt; line-height: 1.35; }}
.foot div {{ border: .8pt solid #000; border-radius: 1.5mm; padding: 2mm 3mm; min-height: 17mm; }}
.foot b {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 11pt; display: block; margin-bottom: .8mm; }}
</style></head><body><div class="page">
<div class="top"><div><h1>Session log</h1><p>Do the numbers in order. Print one copy per session.</p></div>
<div class="times"><b>Date</b><span></span><b>Start time</b><span></span><b>Finish time</b><span></span></div></div>
<table>
<tr class="hdr"><td></td><td></td><td></td><td>Set 1</td><td>Set 2</td><td>Set 3</td></tr>
{rows}
</table>
<div class="foot">
<div><b>Too easy?</b>If you got 15 or more reps on every set, next session use a stronger band or the harder version (feet raised for push-ups, slower lowering, back foot on a step).</div>
<div><b>Notes</b>Anything that hurt, felt off or was too hard:</div>
</div>
</div></body></html>'''
open(OUT,"w").write(page); print("ok")
