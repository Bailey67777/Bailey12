# Two-sided A4 workout sheet with real exercise photos (free-exercise-db, public domain)
import base64, io, html, sys
from PIL import Image
IMG = sys.argv[1]; OUT = sys.argv[2]
ACC = "#1d5fbf"

def photo(name, i, label):
    im = Image.open(f"{IMG}/{name}__{i}.jpg").convert("RGB")
    im.thumbnail((640, 640))
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=78)
    b = base64.b64encode(buf.getvalue()).decode()
    lab = f'<span class="lab">{label}</span>' if label else ""
    return f'<figure><img src="data:image/jpeg;base64,{b}" alt="">{lab}</figure>'

# n: (name, sets, cue, [(img, idx, label)...], swap-note or "")
EX = [
 (1, "Rooted calf raise", "2 sets of 12, slow",
  "Barefoot if you can. Press through the whole ball of the foot, all five toes, and keep the inner ankle bones high as you rise. GOATA and Hyperarch foot work.",
  [("Calf_Raises_-_With_Bands",0,"Start"),("Calf_Raises_-_With_Bands",1,"Up")], "No band needed for this one."),
 (2, "Pogo hops", "3 sets of 20",
  "The same bounce as skipping, without a rope. Knees almost straight, ankles stiff, spring off the balls of your feet. This is the Hyperarch hop.",
  [("Rope_Jumping",0,""),("Rope_Jumping",1,"")], ""),
 (3, "Squat to hinge", "6 slow reps",
  "Sink into a deep squat (photo 1), then push your hips back and up into a hinge with a long back (photo 2). Flow between the two. GOATA calls this tail back, crown forward.",
  [("Bodyweight_Squat",1,"1"),("Band_Good_Morning",0,"2")], ""),
 (4, "Cat and cow", "8 slow reps",
  "On hands and knees. Round your back up to the sky, then let it sink as you lift your chest. Move one vertebra at a time.",
  [("Cat_Stretch",0,""),("Cat_Stretch",1,"")], ""),
 (5, "Floor posture lie", "10 slow breaths",
  "Masoero's wall game, done on the floor: the mat is your wall. Knees bent, feet flat, let your lower back lengthen onto the mat. Don't push your head back into it.",
  [("Pelvic_Tilt_Into_Bridge",0,"")], ""),
 (6, "Band pull-apart", "2 sets of 12",
  "Band at armpit height, arms long. Pull it apart, ribs up, shoulders down, then return slowly. On the last rep, hold the band just taut in front of you for 5 breaths, elbows out, down and forward (Masoero's stick hold).",
  [("Band_Pull_Apart",0,"Start"),("Band_Pull_Apart",1,"Apart")], ""),
 (7, "Push-ups", "3 sets of 8 to 15",
  "Hands under your shoulders, body one straight line, chest down to a fist off the mat. Too easy? Feet on a step, or a band across your upper back.",
  [("Pushups",0,"Up"),("Pushups",1,"Down")], ""),
 (8, "Band row", "3 sets of 10 to 15",
  "Sit on the mat, legs out, band round your feet. Pull your hands to your lower ribs, squeeze your shoulder blades, return slowly.",
  [("Seated_Cable_Rows",0,"Start"),("Seated_Cable_Rows",1,"Pull")], "Photo uses a cable. With a band it's the same move."),
 (9, "Band shoulder press", "3 sets of 8 to 15",
  "Stand on the band, hands at your shoulders. Press straight up until your arms lock out, then lower slowly. Ribs down, don't lean back.",
  [("Shoulder_Press_-_With_Bands",0,"Start"),("Shoulder_Press_-_With_Bands",1,"Up")], ""),
 (10, "Pull-ups", "3 sets, stop 1 or 2 reps short",
  "Use your bar if you can get to it. Hang with straight arms, pull until your chin is over the bar, lower under control.",
  [("Pullups",0,"Hang"),("Pullups",1,"Up")], "No bar today? Do 3 more sets of number 6 with a stronger band."),
 (11, "Split squat", "3 sets of 8 to 12 each leg",
  "Long stride. Drop the back knee straight down until it nearly touches the mat, push back up through the front foot. Harder: back foot on a step.",
  [("Split_Squats",0,"Start"),("Split_Squats",1,"Down")], ""),
 (12, "One-leg RDL", "2 sets of 8 to 12 each leg",
  "Stand on one leg with the band under that foot. Hinge forward slowly, back long, other leg reaching behind you. You should feel the back of your thigh.",
  [("Kettlebell_One-Legged_Deadlift",0,"Start"),("Kettlebell_One-Legged_Deadlift",1,"Hinge")], "Photo uses a kettlebell. With a band it's the same move."),
 (13, "Band lateral raise", "2 sets of 12 to 20",
  "Stand on the band. Raise your arms out to the sides to shoulder height, elbows slightly bent and leading. Lower slowly.",
  [("Lateral_Raise_-_With_Bands",0,"Start"),("Lateral_Raise_-_With_Bands",1,"Up")], ""),
 (14, "Band curl", "2 sets of 10 to 15",
  "Stand on the band. Elbows pinned to your sides, curl up, squeeze, lower slowly.",
  [("Dumbbell_Bicep_Curl",0,"Start"),("Dumbbell_Bicep_Curl",1,"Up")], "Photo uses dumbbells. With a band it's the same move."),
 (15, "Close-grip push-ups", "2 sets of 8 to 15",
  "Hands close together under your chest, elbows brushing your sides. This one hits the triceps. Drop to your knees if needed.",
  [("Push-Ups_-_Close_Triceps_Position",0,"Up"),("Push-Ups_-_Close_Triceps_Position",1,"Down")], ""),
 (16, "Superman", "2 sets of 10",
  "Lie face down, arms overhead. Lift arms, chest and legs a few centimetres, squeeze your glutes, hold for one breath, lower slowly.",
  [("Superman",0,"Down"),("Superman",1,"Up")], ""),
 (17, "Plank", "2 holds of 5 slow breaths",
  "Forearms under your shoulders, body straight from head to heels. Squeeze your glutes and brace your stomach.",
  [("Plank",1,"")], ""),
 (18, "Neck push", "5 pushes each way",
  "Hands behind your head, push your head back into them without letting it move, for one slow breath. Then hands on your forehead and push forward.",
  [("Isometric_Neck_Exercise_-_Front_And_Back",0,""),("Isometric_Neck_Exercise_-_Front_And_Back",1,"")], ""),
 (19, "Child's pose breathing", "10 slow breaths",
  "Sit back on your heels, arms long, forehead on the mat. Breathe in through your nose, then out for longer than you breathed in.",
  [("Childs_Pose",0,""),("Childs_Pose",1,"")], ""),
]
BY = {e[0]: e for e in EX}

def card(n):
    _, name, sets, cue, pics, swap = BY[n]
    figs = "".join(photo(a, b, c) for a, b, c in pics)
    one = " one" if len(pics) == 1 else ""
    sw = f'<p class="swap">{html.escape(swap)}</p>' if swap else ""
    return f'''<article class="card">
<header><span class="n">{n}</span><h3>{html.escape(name)}</h3><span class="sets">{html.escape(sets)}</span></header>
<div class="pics{one}">{figs}</div>
<p class="cue">{html.escape(cue)}</p>{sw}
</article>'''

def sec(title, mins, note):
    return f'<div class="sec"><h2>{title}</h2><span class="min">{mins}</span><p>{note}</p></div>'

side1 = f'''<section class="page">
<div class="top">
  <h1>Outside session</h1>
  <p>Yoga mat and bands, about 45 minutes. Go through the numbers in order, 3 to 4 times a week. Side 2 is on the back.</p>
</div>
<div class="grid">
{sec("Warm-up", "about 10 min", "Slow and careful. This wakes up your feet, spine and posture.")}
{card(1)}{card(2)}{card(3)}{card(4)}{card(5)}{card(6)}
{sec("Strength", "about 30 min", "Do all the sets of one exercise, then move to the next. Rest until your breathing settles between sets. Stop every set 1 or 2 reps before you'd fail.")}
{card(7)}{card(8)}{card(9)}{card(10)}
</div>
<p class="turn">Turn over for 11 to 19</p>
</section>'''

side2 = f'''<section class="page">
<div class="top small"><h1>Outside session, side 2</h1></div>
<div class="grid">
{sec("Strength, continued", "", "Same rules: all the sets, rest, then the next number.")}
{card(11)}{card(12)}{card(13)}{card(14)}{card(15)}
<article class="card rules">
<h3>Getting stronger</h3>
<p>When you can do the top number of reps on every set with clean form, make it harder next time: a stronger band, a slower lowering, or the harder version in the text.</p>
<p>Every couple of weeks, film yourself on number 5 and the hold at the end of number 6. You can't feel posture properly; the video shows it.</p>
<p>Photos: Free Exercise DB (public domain).</p>
</article>
{sec("Wind-down", "about 5 min", "Slow everything down. This part helps you sleep if you train in the evening.")}
{card(16)}{card(17)}{card(18)}{card(19)}
</div>
</section>'''

page = f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Outside session</title>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;700;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>
@page {{ size: A4; margin: 0; }}
* {{ box-sizing: border-box; margin: 0; padding: 0; }}
body {{ font-family: Barlow, sans-serif; color: #000; -webkit-print-color-adjust: exact; print-color-adjust: exact; }}
.page {{ width: 210mm; height: 297mm; padding: 7mm 8mm 6mm; display: flex; flex-direction: column; gap: 2mm; break-after: page; overflow: hidden; }}
.top {{ display: flex; align-items: baseline; gap: 5mm; border-bottom: 2pt solid #000; padding-bottom: 1.6mm; }}
.top h1 {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 28pt; line-height: .9; flex: none; }}
.top.small h1 {{ font-size: 18pt; }}
.top p {{ font-size: 8.6pt; line-height: 1.25; font-weight: 500; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.2mm 3mm; align-content: start; }}
.sec {{ grid-column: 1 / -1; display: flex; align-items: baseline; gap: 2.5mm; margin-top: .6mm; }}
.sec h2 {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 15pt; line-height: 1; }}
.sec .min {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 10.5pt; color: {ACC}; flex: none; }}
.sec p {{ font-size: 7.8pt; line-height: 1.2; }}
.card {{ border: .8pt solid #000; border-radius: 2mm; padding: 1.6mm 2mm 1.8mm; display: flex; flex-direction: column; gap: 1.1mm; }}
.card header {{ display: flex; align-items: baseline; gap: 1.8mm; }}
.n {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 17pt; line-height: .8; color: #fff; background: {ACC}; border-radius: 1.2mm; min-width: 7.4mm; text-align: center; padding: 1mm 1mm .6mm; align-self: center; }}
h3 {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 13pt; line-height: 1; flex: 1; }}
.sets {{ font-weight: 600; font-size: 8.6pt; text-align: right; flex: none; max-width: 40mm; line-height: 1.1; }}
.pics {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm; }}
.pics.one {{ grid-template-columns: 1fr; }}
figure {{ position: relative; height: 23mm; overflow: hidden; border-radius: 1mm; background: #ddd; }}
figure img {{ width: 100%; height: 100%; object-fit: cover; object-position: 50% 55%; display: block; }}
.pics.one figure img {{ object-position: 50% 62%; }}
.lab {{ position: absolute; left: 1mm; top: 1mm; background: #fff; color: #000; font-family: "Barlow Condensed"; font-weight: 700; font-size: 8pt; line-height: 1; padding: .6mm 1.2mm; border-radius: .8mm; }}
.cue {{ font-size: 7.7pt; line-height: 1.25; }}
.swap {{ font-size: 7.2pt; line-height: 1.2; color: {ACC}; font-weight: 600; }}
.rules {{ justify-content: center; gap: 1.6mm; background: #eef3fb; border-color: {ACC}; }}
.rules h3 {{ flex: none; }}
.rules p {{ font-size: 7.8pt; line-height: 1.3; }}
.rules p:last-child {{ font-size: 6.6pt; color: #555; }}
.turn {{ margin-top: auto; text-align: right; font-family: "Barlow Condensed"; font-weight: 700; font-size: 11pt; color: {ACC}; }}
</style></head><body>
{side1}
{side2}
</body></html>'''
open(OUT, "w").write(page)
print("ok")
