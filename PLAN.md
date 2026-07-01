# Kisan Mitra — 6-Day Execution Plan
**Deadline:** Mon Jul 6, 11:59 PM PT  ·  (Tue Jul 7, 12:29 PM IST for you)
**Status target:** polished demo, 5/6 course concepts, all 4 required assets submitted.

Deliverables the judges need (all four are mandatory):
1. Kaggle Writeup (≤2,500 words) — 30 pts of scoring lives here + video
2. Media gallery with cover image + the video
3. YouTube video (≤5 min)
4. Public project link (GitHub repo is acceptable)

---

## Day 1 (Tue Jul 1) — Get it running locally
- [ ] `pip install -r requirements.txt`, create `.env` with your Gemini key.
- [ ] `adk web .` → confirm `kisan_mitra` loads and answers a basic query.
- [ ] Run the 4 demo-script lines from the README; confirm routing + memory + guardrail all fire.
- [ ] `pytest -q` → all green.
- [ ] Fix any ADK 2.0 API drift (callback signatures / imports) if `adk web` complains — the scaffold targets ADK 2.0 but pin the exact version you install.
**End state:** working agent on your laptop.

## Day 2 (Wed Jul 2) — MCP + polish the behavior
- [ ] Run `python mcp_server/server.py`; confirm it starts.
- [ ] (Optional, high-value) Wire the MCP server into the agent via ADK `MCPToolset` so at least one tool path goes through MCP — mention this in the video.
- [ ] Tune the root instruction: test Hindi + Marathi replies actually come back in-language. Adjust wording until it's reliable.
- [ ] Add 1 more demo field if you want variety in the video.
**End state:** MCP interoperability demonstrable; multilingual reliable.

## Day 3 (Thu Jul 3) — Deploy + harden
- [ ] `./deploy.sh <project> asia-south1` → get a live Cloud Run URL (this is your public project link AND the Deployability concept on video).
- [ ] If deploy fights you, don't burn >3 hrs — GitHub repo alone satisfies the "public project link" requirement. Deployment is bonus, not required.
- [ ] Add one more guardrail test or an adversarial input to show in the security segment.
- [ ] Write the repo's final commit history clean (no key ever committed — double check `git log -p | grep -i AIza`).
**End state:** live URL (ideal) or clean public repo (sufficient).

## Day 4 (Fri Jul 4) — Record the video
- [ ] Script (5 min hard cap): Problem (45s) → Why agents (30s) → Architecture diagram (60s) → Live demo incl. Hindi query + guardrail block (2 min) → The build/tech + concepts hit (45s).
- [ ] Screen-record the `adk web` demo; show the injection attempt getting blocked — judges love visible security.
- [ ] Show the architecture diagram from the README on screen while narrating.
- [ ] Upload to YouTube (public or unlisted-public). Grab the link.
**End state:** video live on YouTube.

## Day 5 (Sat Jul 5) — Writeup + media
- [ ] Draft the ≤2,500-word Kaggle Writeup (I can generate this for you — say the word). Structure: Title, subtitle, Problem, Why agents, Architecture (embed diagram), Concepts demonstrated table, Journey/challenges, Impact.
- [ ] Make a cover image (required). Simple: the architecture diagram or a title card with a wheat field. Canva is fine.
- [ ] Attach video + cover image to the media gallery.
- [ ] Select track: **Agents for Good**.
**End state:** writeup drafted, media attached.

## Day 6 (Sun Jul 6) — Submit with buffer
- [ ] Final read of writeup against the rubric (problem/solution/architecture/journey — one paragraph each minimum).
- [ ] Verify: repo public, video public, project link works in incognito (no login wall), cover image present.
- [ ] Click **Submit** (not just Save) — drafts are not judged.
- [ ] Submit by midday your time — do NOT wait for the 12:29 PM IST wire; leave hours of buffer.
**End state:** SUBMITTED.

---

### Scoring cheat-sheet (where points are)
- Technical implementation: **50** → your multi-agent code + tool use (strong here already).
- Documentation: **20** → README (done — keep it current).
- Core concept & value: **10** → the "for Good" farmer-access story.
- Video: **10** → clarity in 5 min.
- Writeup: **10** → problem/solution/architecture/journey.

### Risk log
- **ADK version drift** — most likely Day-1 blocker; pin your version, fix callback signatures if needed.
- **Live demo flakiness in video** — mock data prevents this; record when it's behaving.
- **Time sink on deploy** — cap it; repo link is sufficient.
- **Forgetting to click Submit** — the classic loss. Set an alarm for Sunday.
