---
trigger: always_on
---

# Unified Project Context & Claude Synchronization Rule

1. **Single Source of Truth:** Always read and obey `CLAUDE.md` and `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md` in `C:\Users\ubvip\Documents\1 okadai\doctoral`.
2. **File Output Location:**
   - All project files must reside within `C:\Users\ubvip\Documents\1 okadai\doctoral`.
   - **Claude Code** saves new experimental scripts, outputs, and intermediate figures inside `C:\Users\ubvip\Documents\1 okadai\doctoral\claude_workspace\` (`scripts/`, `outputs/`, `figures/`) unless explicitly instructed by the user to overwrite a root canonical file.
   - **Antigravity** saves and updates canonical root documents (Markdown) and `papers/`. **All `.pptx` presentations and all images/diagrams (PNG/SVG, `presentations/`, `figures/`) are made by Claude** (decided 2026-11-10). Antigravity does not create or edit `.pptx`/images; it requests them from Claude and references them by path.
3. **Synchronization Rule:** Whenever a major research milestone, formula update, or new file is added to the project, keep `CLAUDE.md` updated so that Claude Code and Antigravity remain 100% synchronized.
4. **GPT / Codex:** Independent reviewer & red-team; writes only to `codex_workspace/reviews/`. Antigravity applies document fixes Codex proposes, after `@avip` approves.
5. **Manuscripts:** Antigravity maintains C1/J1 LaTeX in `papers/` (`C1_ICCE-TW_2027/`, `J1_IEEE_Access/`); every number must link to a file in `claude_workspace/outputs/`.
6. **Two Machines, One Repo:** `C:\Users\ubvip\Documents\1 okadai\doctoral` (Windows PC) and `/home/vipkas/Documents/doctoral` (Linux) are separate clones of `github.com/avipfirdaus/doctoral`, synced only via git. Use the path of the machine you run on; `C:\...\doctoral\X` means `<repo root>/X`.
7. **Orchestration:** When dispatched by the Ghostex coordinator, follow `orchestration/COORDINATOR_BRIEF.md` and the task brief in `orchestration/briefs/`; write cross-agent reports to `orchestration/reports/`.
8. **Skills Sync:** `.agents/skills/` and `.claude/skills/` must stay identical; edit both together.
9. **Folder Structure & Versioning:** Follow `CLAUDE.md` §5 — slides (Claude) in `presentations/` (`proposal/`, `progress_report/`, `notes/`, `generators/`), diagrams in `figures/`, shared code in `scripts/`, data in `data/`; name evolving files `<Topic>_v<N>_<YYYY-MM-DD>.<ext>`; a new version is a new file; move superseded versions to `_archive/<same path>/`; never delete.
