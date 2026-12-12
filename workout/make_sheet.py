# Two-sided A4 workout sheet: stills from YouTube demo videos + QR code to each video
import base64, io, html, sys, json
from PIL import Image
import qrcode, qrcode.image.svg
YT = sys.argv[1]; OUT = sys.argv[2]
ACC = "#1d5fbf"
cands = json.load(open(f"{YT}/cands.json"))
CH = {v["id"]: v["ch"] for lst in cands.values() for v in lst}

def still(vid, f, label):
    im = Image.open(f"{YT}/{vid}_{f}.jpg").convert("RGB")
    w, h = im.size
    im = im.crop((0, round(h*0.125), w, round(h*0.875)))  # drop letterbox bars -> 16:9
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=85)
    lab = f'<span class="lab">{label}</span>' if label else ""
    return f'<figure><img src="data:image/jpeg;base64,{base64.b64encode(buf.getvalue()).decode()}" alt="">{lab}</figure>'

def qr(vid):
    q = qrcode.QRCode(border=0, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(f"https://youtu.be/{vid}"); q.make(fit=True)
    m = q.get_matrix(); n = len(m)
    rects = "".join(f'<rect x="{x}" y="{y}" width="1.02" height="1.02"/>' for y, row in enumerate(m) for x, v in enumerate(row) if v)
    return f'<svg class="qr" viewBox="0 0 {n} {n}" shape-rendering="crispEdges">{rects}</svg>'

# n: name, sets, cue, stills [(video, frame, label)], main video for QR, note
EX = {
 1: ("Rooted calf raise", "2 sets of 12, slow", "Barefoot if you can. Press through the whole ball of the foot, all five toes, and keep the inner ankle bones high as you rise. Flat ground is fine; the video uses a step.", [("gUEffJQ2IdU","hq1","Down"),("gUEffJQ2IdU","hq3","Up")], "gUEffJQ2IdU", ""),
 2: ("Pogo hops", "3 sets of 20", "Knees almost straight, ankles stiff, small fast bounces off the balls of your feet. This is the Hyperarch hop.", [("lz6BM6WyJ0k","hq2",""),("lz6BM6WyJ0k","hq3","")], "lz6BM6WyJ0k", ""),
 3: ("Squat to hinge", "6 slow reps", "Sink into a deep squat, then push your hips back and up into a hinge with a long back. Flow between the two. This is GOATA's own video.", [("A3OG_oBfMFU","hq1","Squat"),("A3OG_oBfMFU","hq3","Hinge")], "A3OG_oBfMFU", ""),
 4: ("Cat and cow", "8 slow reps", "On hands and knees. Round your back up to the sky, then let it sink as you lift your chest. Move one vertebra at a time.", [("LIVJZZyZ2qM","hq1",""),("LIVJZZyZ2qM","hqdefault","")], "LIVJZZyZ2qM", ""),
 5: ("Floor posture lie", "10 slow breaths", "Masoero's wall game done on the floor: the mat is your wall. Knees bent, feet flat, a book or folded top under your head. Let your back lengthen onto the mat.", [("NhxMNou1Tfo","hqdefault",""),("NhxMNou1Tfo","hq1","")], "NhxMNou1Tfo", ""),
 6: ("Band pull-apart", "2 sets of 12", "Band at armpit height, arms long. Pull it apart, ribs up, shoulders down, return slowly. On the last rep, hold it just taut in front for 5 breaths (Masoero's stick hold).", [("osRimvxXlKQ","hq1","Start"),("osRimvxXlKQ","hqdefault","Apart")], "osRimvxXlKQ", ""),
 7: ("Push-ups", "3 sets of 8 to 15", "Hands under your shoulders, body one straight line, chest down to a fist off the mat. Too easy? Feet on a step, or a band across your upper back.", [("IODxDxX7oi4","hq3","Up"),("IODxDxX7oi4","hq1","Down")], "IODxDxX7oi4", ""),
 8: ("Band row", "3 sets of 10 to 15", "Sit on the mat, legs out, band round your feet. Pull your hands to your lower ribs, squeeze your shoulder blades, return slowly.", [("whSXi-EXbqI","hq1","Start"),("whSXi-EXbqI","hq3","Pull")], "whSXi-EXbqI", ""),
 9: ("Band shoulder press", "3 sets of 8 to 15", "Stand on the band, hands at your shoulders. Press straight up until your arms lock out, then lower slowly. Ribs down, don't lean back.", [("Zli1UXH9ZeE","hq1","Up"),("Zli1UXH9ZeE","hq3","Side view")], "Zli1UXH9ZeE", ""),
 10: ("Pull-ups", "3 sets, stop 1 or 2 reps short", "Use your bar if you can get to it. Hang with straight arms, pull until your chin is over the bar, lower under control.", [("XB_7En-zf_M","hq1","Hang"),("XB_7En-zf_M","hq2","Pull")], "XB_7En-zf_M", "No bar today? Do 3 more sets of number 6 with a stronger band."),
 11: ("Split squat", "3 sets of 8 to 12 each leg", "Long stride. Drop the back knee straight down until it nearly touches the mat, push back up through the front foot. Harder: back foot on a step.", [("hXpGSa5HYqY","hq2","Up"),("hXpGSa5HYqY","hq1","Down")], "hXpGSa5HYqY", "The video holds a weight. Bodyweight or a band works the same."),
 12: ("One-leg RDL", "2 sets of 8 to 12 each leg", "Band under the standing foot. Hinge forward slowly, back long, other leg reaching behind you. You should feel the back of your thigh.", [("AKSgIDXCO34","hq1","Start"),("AKSgIDXCO34","hq2","Hinge")], "AKSgIDXCO34", ""),
 13: ("Band lateral raise", "2 sets of 12 to 20", "Stand on the band. Raise your arms out to the sides to shoulder height, elbows slightly bent and leading. Lower slowly.", [("yfNg5sFndbw","hq1","Start"),("yfNg5sFndbw","hq3","Up")], "yfNg5sFndbw", ""),
 14: ("Band curl", "2 sets of 10 to 15", "Stand on the band. Elbows pinned to your sides, curl up, squeeze, lower slowly.", [("AaA7Yj3zHiU","hq2","Down"),("AaA7Yj3zHiU","hq1","Up")], "AaA7Yj3zHiU", ""),
 15: ("Close-grip push-ups", "2 sets of 8 to 15", "Hands close together under your chest, elbows brushing your sides. This one hits the triceps. Drop to your knees if needed.", [("F1Lq9LnyvVc","hq1","Up"),("F1Lq9LnyvVc","hq2","Down")], "F1Lq9LnyvVc", ""),
 16: ("Superman", "2 sets of 10", "Lie face down, arms overhead. Lift arms, chest and legs a few centimetres, squeeze your glutes, hold for one breath, lower slowly.", [("J9zXkxUAfUA","hq1","Down"),("J9zXkxUAfUA","hq2","Up")], "J9zXkxUAfUA", ""),
 17: ("Plank", "2 holds of 5 slow breaths", "Forearms under your shoulders, body straight from head to heels. Squeeze your glutes and brace your stomach.", [("3QZlgJ40LfU","hq1","Set up"),("3QZlgJ40LfU","hq3","Hold")], "3QZlgJ40LfU", ""),
 18: ("Neck push", "5 pushes each way", "Hand on your forehead, push your head into it without letting it move, for one slow breath. Then hands behind your head and push back.", [("WnKcq1Uh8m4","hq1","Forward"),("iCiOE7pKVRk","hq2","Back")], "WnKcq1Uh8m4", ""),
 19: ("Child's pose breathing", "10 slow breaths", "Sit back on your heels, arms long, forehead on the mat. Breathe in through your nose, then out for longer than you breathed in.", [("kH12QrSGedM","hq1","Start"),("kH12QrSGedM","hq3","Rest")], "kH12QrSGedM", ""),
}

def card(n):
    name, sets, cue, stills, main, note = EX[n]
    figs = "".join(still(*s) for s in stills)
    one = " one" if len(stills) == 1 else ""
    nt = f'<p class="swap">{html.escape(note)}</p>' if note else ""
    return f'''<article class="card">
<header><span class="n">{n}</span><h3>{html.escape(name)}</h3><span class="sets">{html.escape(sets)}</span></header>
<div class="row"><div class="pics{one}">{figs}</div><div class="qrbox">{qr(main)}<span>Scan to watch</span></div></div>
<p class="cue">{html.escape(cue)}</p>{nt}
<p class="src">Video: {html.escape(CH.get(main,"") if CH.get(main,"") not in ("","NA") else "YouTube")}</p>
</article>'''

def sec(title, mins, note):
    m = f'<span class="min">{mins}</span>' if mins else ""
    return f'<div class="sec"><h2>{title}</h2>{m}<p>{note}</p></div>'

side1 = f'''<section class="page">
<div class="top"><h1>Outside session</h1>
<p>Yoga mat and bands, about 45 minutes. Go through the numbers in order, 3 to 4 times a week. Not sure how a move goes? Scan its code and watch the video. Side 2 is on the back.</p></div>
<div class="grid">
{sec("Warm-up", "about 10 min", "Slow and careful. This wakes up your feet, spine and posture.")}
{"".join(card(i) for i in range(1,7))}
{sec("Strength", "about 30 min", "Do all the sets of one exercise, then move to the next. Rest until your breathing settles. Stop every set 1 or 2 reps before you'd fail.")}
{"".join(card(i) for i in range(7,11))}
</div>
<p class="turn">Turn over for 11 to 19</p>
</section>'''

side2 = f'''<section class="page">
<div class="top small"><h1>Outside session, side 2</h1></div>
<div class="grid">
{sec("Strength, continued", "", "Same rules: all the sets, rest, then the next number.")}
{"".join(card(i) for i in range(11,16))}
<article class="card rules"><h3>Getting stronger</h3>
<p>When you can do the top number of reps on every set with clean form, make it harder next time: a stronger band, a slower lowering, or the harder version in the text.</p>
<p>Every couple of weeks, film yourself on number 5 and the hold at the end of number 6. You can't feel posture properly; the video shows it.</p>
<p>Pictures are stills from the YouTube videos named on each card.</p></article>
{sec("Wind-down", "about 5 min", "Slow everything down. This part helps you sleep if you train in the evening.")}
{"".join(card(i) for i in range(16,20))}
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
.top p {{ font-size: 8.4pt; line-height: 1.25; font-weight: 500; }}
.grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 2.2mm 3mm; align-content: start; }}
.sec {{ grid-column: 1 / -1; display: flex; align-items: baseline; gap: 2.5mm; margin-top: .6mm; }}
.sec h2 {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 15pt; line-height: 1; }}
.sec .min {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 10.5pt; color: {ACC}; flex: none; }}
.sec p {{ font-size: 7.8pt; line-height: 1.2; }}
.card {{ border: .8pt solid #000; border-radius: 2mm; padding: 1.6mm 2mm 1.5mm; display: flex; flex-direction: column; gap: 1.1mm; }}
.card header {{ display: flex; align-items: baseline; gap: 1.8mm; }}
.n {{ font-family: "Barlow Condensed"; font-weight: 800; font-size: 17pt; line-height: .8; color: #fff; background: {ACC}; border-radius: 1.2mm; min-width: 7.4mm; text-align: center; padding: 1mm 1mm .6mm; align-self: center; }}
h3 {{ font-family: "Barlow Condensed"; font-weight: 700; font-size: 13pt; line-height: 1; flex: 1; }}
.sets {{ font-weight: 600; font-size: 8.6pt; text-align: right; flex: none; max-width: 40mm; line-height: 1.1; }}
.row {{ display: grid; grid-template-columns: 1fr 17mm; gap: 1.6mm; align-items: center; }}
.pics {{ display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm; }}
.pics.one {{ grid-template-columns: 1fr; }}
figure {{ position: relative; aspect-ratio: 16 / 9; overflow: hidden; border-radius: 1mm; background: #ddd; }}
.pics.one figure {{ aspect-ratio: auto; height: 100%; min-height: 19.8mm; }}
figure img {{ width: 100%; height: 100%; object-fit: cover; display: block; }}
.lab {{ position: absolute; left: 1mm; top: 1mm; background: #fff; color: #000; font-family: "Barlow Condensed"; font-weight: 700; font-size: 8pt; line-height: 1; padding: .6mm 1.2mm; border-radius: .8mm; }}
.qrbox {{ display: flex; flex-direction: column; align-items: center; gap: .6mm; }}
.qr {{ width: 16mm; height: 16mm; display: block; }}
.qrbox span {{ font-family: "Barlow Condensed"; font-weight: 600; font-size: 7pt; line-height: 1; color: {ACC}; }}
.cue {{ font-size: 7.7pt; line-height: 1.25; }}
.swap {{ font-size: 7.2pt; line-height: 1.2; color: {ACC}; font-weight: 600; }}
.src {{ font-size: 6.3pt; color: #666; line-height: 1; margin-top: auto; }}
.rules {{ justify-content: center; gap: 1.6mm; background: #eef3fb; border-color: {ACC}; }}
.rules h3 {{ flex: none; }}
.rules p {{ font-size: 7.8pt; line-height: 1.3; }}
.rules p:last-child {{ font-size: 6.6pt; color: #555; }}
.turn {{ margin-top: auto; text-align: right; font-family: "Barlow Condensed"; font-weight: 700; font-size: 11pt; color: {ACC}; }}
</style></head><body>{side1}{side2}</body></html>'''
open(OUT, "w").write(page); print("ok")
