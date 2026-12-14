# Outdoor workout plan: where things stand

Read this first in a new chat to pick up the plan.

## Setup
- Outside, on a yoga mat on a grass field. Bodyweight only: Hugo lost his bands (Dec 2026), and there are no weights, no wall and no pull-up bar. A hoodie is the only prop.
- Cardio is done elsewhere, so the 45 minutes has none.
- Goals: muscle and aesthetics, better sleep, posture (GOATA, fascia and Alexander Technique ideas).
- Same full-body routine every session, logged on a printed A4 sheet, one per session.

## Files
- `session-1.html` / `session-1.pdf`: the current one-page green log.
- `make_log.py`: makes the log. Run `python3 make_log.py OUT.html NUM`.
- `outside-session.html`: older photo sheet. It is out of date and still has pull-ups at #10.

## Exercises
**Warm-up**
1. Rooted calf raise
2. Pogo hops (on the grass, not the mat)
3. Squat to hinge
4. Cat-cow
5. Floor posture lie (folded hoodie under the head instead of books, about 2–5 cm)
6. Scap push-ups (was band pull-apart)

**Strength** (stop about 2 reps short of failure and write the reps down)
7. Push-ups
8. Reverse snow angels (was band row)
9. Pike push-ups (was band shoulder press)
10. Prone lat pull (was band pulldown, which replaced pull-ups)
11. Split squat
12. One-leg RDL
13. Prone Y-T raise (was band lateral raise)
14. Hoodie curl hold (was band curl)
15. Close-grip push-ups

**Wind-down**
16. Superman
17. Plank
18. Neck push
19. Child's pose breathing

## Rest and supersets
- Supersets: 7+8, 9+10, 12+13 and 14+15. Do one set of each exercise in the pair, then rest about 75 s. Exercise 11 is done on its own.
- Rest without supersets:
  - 90 s between sets for 7–11
  - 60 s between sets for 12–15
  - about 60 s between exercises
- Warm-up and wind-down: no rest, except 20–30 s between sets of pogo hops.
- The wind-down stays in, for sleep and posture.

## Demo playlist (one video for each number, 1–19)
Out of date for 6, 8, 9, 10, 13 and 14: those videos still show the band versions.
https://www.youtube.com/watch_videos?video_ids=gUEffJQ2IdU,lz6BM6WyJ0k,A3OG_oBfMFU,LIVJZZyZ2qM,NhxMNou1Tfo,osRimvxXlKQ,IODxDxX7oi4,whSXi-EXbqI,Zli1UXH9ZeE,eLYR0_GwLNA,hXpGSa5HYqY,AKSgIDXCO34,yfNg5sFndbw,AaA7Yj3zHiU,F1Lq9LnyvVc,J9zXkxUAfUA,3QZlgJ40LfU,WnKcq1Uh8m4,kH12QrSGedM

## If he gets new bands
Put the band versions back for 6, 8, 10, 13 and 14 (rows and pulldowns load the back far better). Keep pike push-ups at 9 either way.

## Next step
After Session 1, bring:
- start and finish times
- reps for each set
- posture clips (side and front, before and after)

Then adjust the sets, rest and progressions and make Session 2 in the same green layout. Write the superset pairs in plain words ("7 then 8, back and forth"), not ABCD labels.

## Handover log
- 2026-12-14: Hugo opened "Workout Session 3". Still no Session 1 results reported, so nothing changed: the routine, rest times and `session-1` sheet above are still current. Next step is unchanged: wait for the Session 1 report, then make the next sheet.

- 2026-12-14 (Workout Session 3): Hugo lost his bands. Six band exercises swapped for bodyweight ones (see the list above) and `session-1` remade. Still waiting for his Session 1 report.

## Handover rule (for every chat)
When the chat gets long, or Hugo says something like "new chat called Workout Session N":
1. Update this file with everything new (results, changes, the latest sheet).
2. Commit and push to this same branch.
3. The new chat must sit under the "45 Minutes" chat (session_011VGwxi86PTpZPQdndF6Z9h), never under the current workout chat. So don't call create_session yourself: send_message to the "45 Minutes" session asking it to create the new session on the same repo and branch, titled as Hugo says (usually "Workout Session N"; he trains about twice a week), with a prompt telling it to read `workout/PLAN.md` and follow this rule. Check with get_session that its parent is "45 Minutes".
4. Tell him the new chat's name.

General fitness topic: give Hugo straight answers, no Socratic questioning, no A-level mentions.
