# Builds workout/outside-session.html (A4 printable sheet with line-drawn figures)
import html, sys
OUT = sys.argv[1]

INK, FAR, ACC = "#000", "#a9a9a9", "#1d5fbf"

def pl(pts, kind="ink"):
    col = {"ink": INK, "far": FAR, "acc": ACC}[kind]
    w = {"ink": 3, "far": 3, "acc": 1.8}[kind]
    p = " ".join(f"{x},{y}" for x, y in pts)
    return f'<polyline points="{p}" fill="none" stroke="{col}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'

def head(x, y, kind="ink"):
    col = INK if kind == "ink" else FAR
    return f'<circle cx="{x}" cy="{y}" r="5.2" fill="#fff" stroke="{col}" stroke-width="2.6"/>'

def arrow(d, both=False):
    s = ' marker-start="url(#ahs)"' if both else ""
    return f'<path d="{d}" fill="none" stroke="{ACC}" stroke-width="1.8" stroke-linecap="round" marker-end="url(#ah)"{s}/>'

def band(d):
    return f'<path d="{d}" fill="none" stroke="{ACC}" stroke-width="1.6" stroke-dasharray="0" stroke-linecap="round" opacity=".9"/>'

def ground(y=76, x1=4, x2=96):
    return f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" stroke="{INK}" stroke-width="1"/>'

def svg(parts):
    return '<svg viewBox="0 0 100 80" class="fig" aria-hidden="true">' + "".join(parts) + "</svg>"

F = {}
# 1 foot rooting
F[1] = svg([ground(),
    pl([(50,40),(60,50),(58,63),(64,64)], "far"),
    pl([(50,20),(44,29),(38,36)], "far"),
    pl([(50,17),(50,40)]), pl([(50,40),(50,57),(50,71),(57,76)]),
    pl([(50,20),(56,29),(62,36)]), head(50,10),
    arrow("M42 72 L42 63"), f'<circle cx="56" cy="75.5" r="2" fill="{ACC}"/>'])
# 2 leg swing
F[2] = svg([ground(), '<line x1="22" y1="4" x2="22" y2="76" stroke="#000" stroke-width="4"/>',
    pl([(50,40),(62,54),(71,65),(76,61)], "far"), pl([(50,40),(42,55),(35,68),(31,73)], "far"),
    pl([(50,20),(38,26),(25,28)], "far"),
    pl([(50,17),(50,40)]), pl([(50,40),(50,57),(50,73),(56,76)]),
    pl([(50,20),(51,32),(52,42)]), head(50,10),
    arrow("M33 62 Q52 86 74 56", both=True)])
# 3 wall game
F[3] = svg([ground(), '<line x1="27" y1="4" x2="27" y2="76" stroke="#000" stroke-width="2"/>',
    *[f'<line x1="27" y1="{y}" x2="21" y2="{y+5}" stroke="#000" stroke-width="1"/>' for y in range(6, 72, 7)],
    pl([(31,40),(34,57),(37,73),(43,76)]), pl([(31,40),(36,17)]),
    pl([(36,20),(38,32),(41,42)]), head(40,10),
    f'<circle cx="29.5" cy="38" r="1.8" fill="{ACC}"/>', arrow("M62 34 L50 22")])
# 4 wall toe raise
F[4] = svg([ground(), '<line x1="27" y1="4" x2="27" y2="76" stroke="#000" stroke-width="2"/>',
    *[f'<line x1="27" y1="{y}" x2="21" y2="{y+5}" stroke="#000" stroke-width="1"/>' for y in range(6, 72, 7)],
    pl([(31,36),(34,53),(37,69),(43,76)]), pl([(31,36),(36,13)]),
    pl([(36,16),(38,28),(41,38)]), head(40,6),
    f'<circle cx="29.5" cy="34" r="1.8" fill="{ACC}"/>', arrow("M58 66 L58 48")])
# 5 band hold, seated, front view
F[5] = svg([ground(),
    pl([(45,68),(30,71),(54,74)], "far"), pl([(55,68),(70,71),(46,74)]),
    pl([(50,42),(50,68)]), pl([(41,45),(59,45)]),
    pl([(41,45),(36,57),(31,48)]), pl([(59,45),(64,57),(69,48)]),
    band("M31 48 Q50 46 69 48"), head(50,35),
    arrow("M24 60 L30 54"), arrow("M76 60 L70 54")])
# 6 pogo hops
F[6] = svg([ground(),
    pl([(50,15),(45,26),(52,33)], "far"),
    pl([(50,13),(50,36)]), pl([(50,36),(50,53),(50,67),(55,71)]),
    pl([(50,16),(46,27),(53,33)]), head(50,6),
    '<line x1="44" y1="74" x2="40" y2="74" stroke="#000" stroke-width="1"/><line x1="58" y1="74" x2="62" y2="74" stroke="#000" stroke-width="1"/>',
    arrow("M70 66 L70 44", both=True)])
# 7 squat to hinge
F[7] = svg([ground(),
    pl([(26,60),(38,58),(32,73),(38,76)], "far"), pl([(26,60),(32,40)], "far"),
    pl([(32,43),(40,50),(46,52)], "far"), head(35,34, "far"),
    pl([(65,44),(72,59),(72,73),(78,76)]), pl([(65,44),(82,34)]),
    pl([(80,36),(80,47),(80,58)]), head(88,31),
    arrow("M38 26 Q52 12 64 28")])
# 8 band push-up
F[8] = svg([ground(),
    pl([(14,72),(12,76)]), pl([(14,72),(28,66),(42,60),(68,51)]),
    pl([(66,52),(69,64),(71,76)]), head(76,48),
    band("M72 76 C77 58 70 44 61 47 C56 49 61 62 70 76"),
    arrow("M88 40 L88 56")])
# 9 seated band row
F[9] = svg([ground(),
    pl([(30,70),(50,67),(66,72),(69,65)]), pl([(30,70),(30,46)]),
    pl([(30,49),(19,57),(31,62)]), head(31,39),
    band("M31 62 L68 66"), band("M31 61 L68 68"),
    arrow("M58 52 L42 52")])
# 10 pike push-up
F[10] = svg([ground(),
    pl([(40,38),(32,57),(26,72),(23,76)]), pl([(40,38),(55,56)]),
    pl([(55,56),(63,64),(59,76)]), head(60,62),
    arrow("M74 48 L74 64")])
# 11 pull-up
F[11] = svg(['<line x1="22" y1="10" x2="78" y2="10" stroke="#000" stroke-width="3.5" stroke-linecap="round"/>',
    pl([(42,28),(32,24),(36,10)]), pl([(58,28),(68,24),(64,10)]),
    pl([(42,28),(58,28)]), pl([(50,26),(50,52)]),
    pl([(47,52),(46,64),(49,76)]), pl([(53,52),(54,64),(51,76)], "far"),
    head(50,19), arrow("M84 52 L84 32")])
# 12 bulgarian split squat
F[12] = svg([ground(), '<rect x="6" y="62" width="16" height="14" fill="none" stroke="#000" stroke-width="1.6"/>',
    pl([(46,50),(40,68),(24,62),(20,62)], "far"),
    pl([(46,50),(62,52),(60,73),(66,76)]), pl([(46,50),(49,27)]),
    pl([(49,30),(57,38),(54,30)]), head(50,20),
    band("M54 30 Q66 54 62 76"), arrow("M82 40 L82 56")])
# 13 single-leg RDL
F[13] = svg([ground(),
    pl([(52,44),(36,46),(22,48),(19,53)], "far"),
    pl([(52,44),(55,58),(56,73),(62,76)]), pl([(52,44),(73,40)]),
    pl([(71,41),(70,52),(68,63)]), head(80,39),
    band("M68 63 Q66 72 58 76"), arrow("M90 30 Q94 38 90 46")])
# 14 lateral raise, front view
F[14] = svg([ground(),
    pl([(50,18),(50,44)]), pl([(44,21),(56,21)]),
    pl([(44,21),(34,22),(24,22)]), pl([(56,21),(66,22),(76,22)]),
    pl([(47,44),(46,60),(45,75)]), pl([(53,44),(54,60),(55,75)]),
    head(50,11), band("M24 22 Q34 52 45 76"), band("M76 22 Q66 52 55 76"),
    arrow("M16 40 Q14 30 18 24"), arrow("M84 40 Q86 30 82 24")])
# 15 band curl
F[15] = svg([ground(),
    pl([(50,17),(50,40)]), pl([(50,40),(50,57),(50,73),(56,76)]),
    pl([(50,40),(48,57),(47,73),(53,76)], "far"),
    pl([(50,20),(50,33),(59,25)]), head(51,10),
    band("M59 25 Q62 52 54 76"), arrow("M70 40 Q75 32 69 24")])
# 16 overhead triceps
F[16] = svg([ground(),
    pl([(50,46),(44,61),(38,73),(43,76)], "far"),
    pl([(50,46),(58,61),(60,73),(66,76)]), pl([(50,46),(50,24)]),
    pl([(50,27),(55,12),(44,18)]), head(51,17),
    band("M44 18 Q32 48 39 76"), arrow("M66 22 L66 6")])
# 17 neck curl
F[17] = svg([ground(),
    pl([(40,72),(30,58),(22,73),(16,75)]), pl([(40,72),(64,70)]),
    pl([(62,71),(52,74),(44,74)]), head(70,63),
    arrow("M64 50 Q72 46 79 53")])
# 18 hollow hold
F[18] = svg([ground(),
    pl([(48,71),(34,67),(20,63),(16,58)]), pl([(48,71),(64,64)]),
    pl([(64,64),(74,58),(85,54)]), head(70,59),
    arrow("M48 56 L48 66")])
# 19 nose breathing
F[19] = svg([ground(),
    pl([(42,72),(28,72),(14,72),(12,66)]), pl([(42,72),(66,72)]),
    pl([(64,71),(58,64),(51,67)]), head(73,70),
    f'<path d="M80 62 q3 -3 6 0 q3 3 6 0" fill="none" stroke="{ACC}" stroke-width="1.6" stroke-linecap="round"/>',
    f'<path d="M80 56 q3 -3 6 0 q3 3 6 0" fill="none" stroke="{ACC}" stroke-width="1.6" stroke-linecap="round"/>'])

EX = {
 1: ("Foot rooting", "3 slow breaths per side, twice", "Stand on one leg. Press through the whole ball of the foot, all five toes. Inner ankle bone up, heel light."),
 2: ("Leg swings", "15 swings per leg", "Hand on a tree if you wobble. Swing loose from the hip while the standing foot stays rooted."),
 3: ("Wall game", "5 reps", "Stand a fist from a wall or tree and fall back tall. Lower back touches it; head and shoulder blades don't."),
 4: ("Wall toe raise", "4 reps", "Back to the wall, rise onto your toes. Lower back stays on, head stays off. Screw the ankles."),
 5: ("Band hold", "2 holds of 5 slow breaths", "Sit tall. Band taut at armpit height, elbows out, down and forward. Ribs up, shoulders down."),
 6: ("Pogo hops", "3 sets of 20", "Knees nearly straight, ankles stiff. Bounce off the balls of your feet like a spring."),
 7: ("Squat to hinge", "6 slow reps", "Sink into a deep squat, then push your hips back and up into a hinge. Tail back, crown forward."),
 8: ("Band push-up", "8–15 reps", "Band over your upper back, ends under your hands. Ribs high, head forward, no sagging. Chest down to fist height."),
 9: ("Seated band row", "10–15 reps", "Sit tall with the band round your feet. Pull your hands to your lower ribs, squeeze the shoulder blades, return slowly."),
 10: ("Pike push-up", "6–12 reps", "Hips high, hands shoulder-width. Lower the top of your head to just in front of your hands. Harder: feet on a step."),
 11: ("Pull-up or band pulldown", "Pull-ups: stop 1–2 short. Band: 12–15", "Do pull-ups indoors before you head out. Outside: band overhead, wide grip, pull it apart and down to your chest."),
 12: ("Bulgarian split squat", "8–12 reps each leg", "Back foot on a step, log or bench, band under the front foot. Root that foot and drop the back knee straight down."),
 13: ("One-leg RDL", "8–12 reps each leg", "Band under the standing foot. Hinge slowly, counting 3 on the way down. Hips square, back long."),
 14: ("Lateral raise", "12–20 reps", "Stand on the band. Raise your arms out to shoulder height, elbows leading. Lower slowly."),
 15: ("Band curl", "10–15 reps", "Elbows pinned to your sides. Curl up, squeeze, lower slowly."),
 16: ("Overhead triceps", "10–15 reps", "Band under your back foot, hands behind your head. Straighten your arms up, elbows pointing at the sky."),
 17: ("Neck curl and extension", "15 each way", "On your back, tuck your chin and lift your head slowly. Then on your front, lift it back. No jerking."),
 18: ("Hollow hold", "2 holds of 5 slow breaths", "Lower back pressed into the mat. Arms and legs long and low, just off the ground."),
 19: ("Nose breathing", "10 slow breaths", "Lie flat. Breathe in through your nose, then breathe out for longer than you breathed in."),
}

def cell(n, cls=""):
    name, reps, cue = EX[n]
    return f'''<div class="ex {cls}">
  <div class="art"><span class="n">{n}</span>{F[n]}</div>
  <div class="txt"><h3>{html.escape(name)}</h3><p class="reps">{html.escape(reps)}</p><p class="cue">{html.escape(cue)}</p></div>
</div>'''

def pair(letter, rounds, nums, how):
    cells = "".join(cell(n) for n in nums)
    return f'''<div class="set set{len(nums)}">
  <div class="tag"><b>{letter}</b><span>{rounds}</span><em>{how}</em></div>
  {cells}
</div>'''

page = f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Outside session</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
html, body {{ width: 210mm; height: 297mm; }}
body {{ font-family: Barlow, sans-serif; color: #000; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.sheet {{ width: 210mm; height: 297mm; padding: 8mm 9mm 7mm; display: flex; flex-direction: column; gap: 2.6mm; }}
header {{ display: grid; grid-template-columns: 1fr 78mm; gap: 6mm; align-items: end; padding-bottom: 2mm; border-bottom: 2.2pt solid #000; }}
h1 {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 40pt; line-height: .82; letter-spacing: -.5pt; }}
.sub {{ font-size: 9.5pt; margin-top: 2mm; font-weight: 500; }}
.rules {{ list-style: none; font-size: 7.6pt; line-height: 1.3; }}
.rules li {{ padding-left: 3.2mm; position: relative; margin-bottom: .6mm; }}
.rules li::before {{ content: ""; position: absolute; left: 0; top: 1.25mm; width: 1.6mm; height: 1.6mm; background: {ACC}; border-radius: 50%; }}
section {{ display: flex; flex-direction: column; gap: 1.6mm; }}
.bh {{ display: flex; align-items: baseline; gap: 3mm; }}
.bh h2 {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 15pt; line-height: 1; }}
.bh p {{ font-size: 7.8pt; flex: 1; }}
.bh .min {{ font-family: "Barlow Condensed"; font-weight: 600; font-size: 10pt; color: {ACC}; flex: none; }}
.grid3 {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: 1.6mm; }}
.ex {{ display: grid; grid-template-columns: 27mm 1fr; gap: 2mm; align-items: start; border: .7pt solid #000; border-radius: 1.6mm; padding: 1.4mm 2mm 1.4mm 1.4mm; min-height: 25.4mm; }}
.art {{ position: relative; }}
.fig {{ width: 27mm; height: 21.6mm; display: block; }}
.n {{ position: absolute; left: -.2mm; top: -1.2mm; font-family: "Barlow Condensed"; font-weight: 800; font-size: 13pt; line-height: 1; color: {ACC}; }}
h3 {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 11.2pt; line-height: 1.02; }}
.reps {{ font-weight: 600; font-size: 8pt; margin: .5mm 0 .7mm; }}
.cue {{ font-size: 7.5pt; line-height: 1.24; }}
.note {{ grid-column: span 2; border: .7pt dashed #000; border-radius: 1.6mm; padding: 2mm 3mm; font-size: 7.6pt; line-height: 1.32; display: flex; flex-direction: column; justify-content: center; gap: 1mm; }}
.note b {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 10pt; }}
.set {{ display: grid; gap: 1.6mm; align-items: stretch; }}
.set2 {{ grid-template-columns: 17mm 1fr 1fr; }}
.set3 {{ grid-template-columns: 17mm 1fr 1fr 1fr; }}
.set3 .ex {{ grid-template-columns: 21mm 1fr; }}
.set3 .fig {{ width: 21mm; height: 17mm; }}
.tag {{ background: {ACC}; color: #fff; border-radius: 1.6mm; padding: 1.6mm 1.6mm; display: flex; flex-direction: column; justify-content: center; }}
.tag b {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 20pt; line-height: .9; }}
.tag span {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 9.5pt; line-height: 1.05; margin-top: .6mm; }}
.tag em {{ font-style: normal; font-size: 6.8pt; line-height: 1.2; margin-top: .8mm; }}
footer {{ margin-top: auto; font-size: 7pt; display: flex; justify-content: space-between; border-top: .7pt solid #000; padding-top: 1.2mm; }}
</style></head>
<body>
<svg width="0" height="0" style="position:absolute"><defs>
<marker id="ah" viewBox="0 0 8 8" refX="5" refY="4" markerWidth="4.5" markerHeight="4.5" orient="auto"><path d="M0 0 L8 4 L0 8 z" fill="{ACC}"/></marker>
<marker id="ahs" viewBox="0 0 8 8" refX="3" refY="4" markerWidth="4.5" markerHeight="4.5" orient="auto-start-reverse"><path d="M0 0 L8 4 L0 8 z" fill="{ACC}"/></marker>
</defs></svg>
<div class="sheet">
<header>
  <div><h1>Outside session</h1><p class="sub">Yoga mat and bands, about 45 minutes. Same order every time, 3 to 4 times a week.</p></div>
  <ul class="rules">
    <li>End every strength set 1 or 2 reps before you couldn't do another.</li>
    <li>Rest until your breathing settles, then go again. No clock needed.</li>
    <li>Hit the top of the rep range with clean form? Next session, use a stronger band or the harder version.</li>
  </ul>
</header>

<section>
  <div class="bh"><h2>Warm-up: feet, posture, springs</h2><p>Drills from GOATA, Masoero and Hyperarch. Move slowly and pay attention.</p><span class="min">about 12 min</span></div>
  <div class="grid3">
    {cell(1)}{cell(2)}{cell(3)}{cell(4)}{cell(5)}{cell(6)}{cell(7)}
    <div class="note"><b>Before you start</b>
      <span>Every couple of weeks, film yourself doing 3, 4 and 5. Masoero's point is that you can't feel whether you're doing them right; the video shows you.</span>
      <span>Got the pull-up bar? Do number 11 indoors before you head out, then do the rest here.</span></div>
  </div>
</section>

<section>
  <div class="bh"><h2>Strength</h2><p>Go back and forth inside each box. Finish one box before starting the next.</p><span class="min">about 28 min</span></div>
  {pair("A", "3 rounds", [8, 9], "8, then 9, then rest")}
  {pair("B", "3 rounds", [10, 11], "10, then 11, then rest")}
  {pair("C", "3 rounds", [12, 13], "12, then 13, then rest")}
  {pair("D", "2 rounds", [14, 15, 16], "14, 15, 16 in a row, then rest")}
</section>

<section>
  <div class="bh"><h2>Wind-down</h2><p>Slow everything down. This part helps you sleep if you train in the evening.</p><span class="min">about 5 min</span></div>
  <div class="grid3">{cell(17)}{cell(18)}{cell(19)}</div>
</section>

<footer><span>Blue lines show the band. Blue arrows show which way to move.</span><span>Grey limbs are the far side or the other position.</span></footer>
</div>
</body></html>'''
open(OUT, "w").write(page)
print("wrote", OUT)
