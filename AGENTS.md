# DIY REAL — notes for AI agents

A Bridge Lane Labs project. Owner: Derek Augustine (Pittsburgh).
These rules are for every AI agent working here (Claude, Gemini, Copilot, Codex, Cursor and others). This file is the master; `CLAUDE.md` and `GEMINI.md` just import it.
Read `README.md` for what it is, `docs/WORKFLOW.md` for how every Bridge Lane Labs project ships (it points to the handbook; on Derek's PC read `D:\dev\handbook\workflow\`), and `docs/HANDOFF.md` for where things stand. Follow the workflow; don't skip stages.

**Trust the code over the docs; keep README's Status true.** If README says something works, check the code before you build on it. When you add or finish a feature, move it from *Planned* to *What works today*.

## How Derek wants to work
- Derek follows along in VS Code and approves changes. **Explain what you're about to do before doing it**, in plain words.
- Small steps. One change, show it, then the next.
- **Never commit or push without asking first.** Show `git status` / the diff, then wait for a yes.
- Work on a branch and open a pull request; `main` is protected.
- If something is unclear, ask. Don't guess at business decisions (pricing, names, what a product does).
- When you stop, update `docs/HANDOFF.md`: what's done, what's next, anything waiting on Derek.

## Run and check
- Local: `docker compose up --build -d` → http://localhost:8104 , `/health` → `{"status":"ok"}`
- Review link: VS Code task **Review: start session** (or `review.ps1` / `review.sh`)
- Tests: `pip install -r requirements-dev.txt` once, then `python -m pytest` (what and why: `docs/CI.md`). Add or update a test with each change.
- A change is "done" only when it runs from a fresh clone and CI is green.

## Rules
- Ports: only `127.0.0.1:<port>`, never `0.0.0.0`. This project's port is its row in the handbook's port list; don't pick another.
- No secrets in git. `.env` files stay on the machine that needs them.
- Servers have no open web ports; traffic comes through this project's own Cloudflare Tunnel.
- Pin versions (images, actions, packages). No `latest`.
- Production gets only images that passed UAT, via **Promote to production**. Never rebuild for prod.
- Look: the Bridge Lane Labs green screen ([handbook `brand/README.md`](https://github.com/BridgeLaneLabs/handbook/blob/main/brand/README.md)). `site/bll-theme.css` is an exact copy of the handbook's `brand/theme.css`: never edit the copy, change the master and copy it here. No gold, no red.
