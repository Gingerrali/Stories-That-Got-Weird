---
name: daily-flow-video-engine
description: "From 2026-12-22 the user wants Claude to make whole 9+ minute videos itself in Google Flow, 50 seconds (50 free credits) per day; hooks, sarcasm, no happy end, approval gates"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 2fd27be8-0702-4613-8aa6-d9594fda293f
  modified: 2026-12-22T17:35:55.920Z
---

Rules the user gave on 2026-12-22 for the current video (pasted with the master prompt `White man prompt.docx`), in their words where it matters:

- Claude is the "Video AI generating engine": first the idea and concept (following all master-prompt rules) → user approves → then Claude works in **Google Flow** itself (the in-app browser, as with Restaurant Bill on 2026-12-22, see [[white-hero-prompt-workflow]]).
- **Login:** at the start of each Flow session / new video, ASK the user to log in to their Google account themselves. Never log in automatically. 2026-12-22 correction: NEVER continue with an account that is already signed in in the browser pane (the pane keeps old sign-ins) and don't ask "continue with this account?" — always ask the user to sign in (they sign out/in themselves; Claude never signs out for them).
- **Daily budget:** 50 free Flow credits a day = 5 clips × 10 s at **360p, 10 credits per clip** ("Omni Flash 2.0" per the user; on 2026-12-22 Flow had Omni 1.2 Flash — check which model is there and that it is still 10 credits). Starting frames with Nano Banana cost 0 credits. Still confirm before spending credits (CLAUDE.md rule).
- **One Flow project per video**, saved in the user's account with everything needed to continue next day (character images, starting frames, clips). Full access granted for that.
- **Length:** longer than 9 minutes (needn't be 9:20) → generate 50 s a day until done; same story, characters and voices throughout.
- **State file:** keep one document with all prompts + a progress ledger (which clips are done), send the updated file after each day's credits are used, so the next day starts where it left off. The repo is the main source of truth anyway.
- **Hooks are the most important thing** — real feelings, sarcasm, modern topics, dilemmas, inequality, unfairness; "hooks should really be hooks".
- Sarcastic, full of unexpected turns tied to modern society; **1–2 emotional moments**; **no happy ending** (end on sarcasm or humour).
- Every clip starts from a different scene/angle; the final frame is never the next starting frame.
- **Before any prompt:** send a summary including the hooks for approval.

**Why:** the user wants a daily routine that produces one long video over ~11 days without re-explaining.

**How to apply:** each day: ask for login → check credits/model → starting frames → 5 clips (ask before spending) → download clips to the video folder → update ledger + send the doc. Voices: Omni takes no voice samples, so fix them in post with `voice-fix/` (Seed-VC), as in Restaurant Bill.

First video under these rules (2026-12-22): the user's OWN idea — a very sarcastic story about the fear of an upcoming World War 3 from the daily news; the hero, humorous and sarcastic, takes unreasonable real-life actions (buys weapons, ends up on the police suspect list, quits his job, trains muscles and with weapons daily, other absurd things). Concept pitched as "He Prepared for World War 3. The Police Prepared for Him.", 55 clips.

2026-12-22: the user overrode the master prompt's no-accessory rule for the hero in the WW3 video: he MAY wear story props (helmet, gas mask, ankle monitor) — "don't make him only carry them in his hand". Write them as removable story props worn only in the clips that say so; don't invent this restriction again.

2026-12-22 (evening): the user started a SECOND daily video in parallel (560 s, their own idea, same rules re-pasted). WW3 keeps going every day in its OWN chat, unchanged. The new video uses a DIFFERENT Google Flow account and a new project, with its own 50 credits a day — so never mix the two videos' accounts, projects or ledgers; ask the user to log in to the new account for the new video.

2026-12-22 (Jason video, second account, project "Jason Weekend"): that account is a Google AI Plus subscription — its credits reset MONTHLY (next 11.01), not 50/day; the user gave 120 credits for 12 clips as a one-off. Flow's UI is now an agent chat on the right: attach start image + characters via the "+" (search box, then click), paste the full prompt, choose "image + characters as references (not a literal start frame)", approve each 10-credit run. Max 4 references (image + 3 characters); 5 fails with "invalid argument" (no charge). Typing in the agent box works with the type action; clipboard paste and fetch from localhost do not. Downloads open a save dialog only the user sees.

2026-12-22 result: Flow "Create character" (image + a Flow voice per character) used in video mode **Ingredients** (picked start frame + characters) kept the hero's voice the same across clips 1–5 — the user listened and confirmed. Use this method by default; Seed-VC only if a voice drifts. Flow downloads open a save dialog Claude can't see: ask the user to save the clips to Downloads.

2026-12-23: Flow's free Nano Banana image quota ran out after ~16 images/day ("usage limit", not charged, did not reset after 12 h). Fallback that worked: make the starting frames in Gemini (gemini.google.com, Create images, same Nano Banana 3, upload the hero photo as reference, 16:9). Claude's own clicks can't copy images (clipboard blocked) and Flow won't take a paste from Claude; the user right-clicks → Copy image (Claude can then save it from the Mac clipboard with osascript) or pastes into Flow themselves. Use x1 images to save quota. Watch Flow settings: switching Image/Video can reset video count to x2 (20 credits) and length to 8 s — always check "10 credits" before generating.
