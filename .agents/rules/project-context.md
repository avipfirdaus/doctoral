---
trigger: always_on
---

# Unified Project Context & Claude Synchronization Rule

> Disinkronkan 2026-11-25: Sinkronisasi peran agen per WORKPLAN v2 (§3) dan CLAUDE.md §7 (Antigravity review menggantikan GPT/Codex).

1. **Single Source of Truth:** Always read and obey `CLAUDE.md` and `MASTER_RESEARCH_PLAN.md` in `C:\Users\ubvip\Documents\1 okadai\doctoral`.
2. **File Output Location:**
   - All project files must reside within `C:\Users\ubvip\Documents\1 okadai\doctoral`.
   - **Claude Code** saves new experimental scripts, outputs, and intermediate figures inside `C:\Users\ubvip\Documents\1 okadai\doctoral\experiments\` (`scripts/`, `results/`, `figures/`) unless explicitly instructed by the user to overwrite a root canonical file.
   - **Antigravity (Penulisan)** saves and updates canonical root documents (Markdown) and `papers/`. **All `.pptx` presentations and all images/diagrams (PNG/SVG, `presentations/`, `figures/`) are made by Claude** (decided 2026-11-10). Antigravity does not create or edit `.pptx`/images; it requests them from Claude and references them by path.
3. **Synchronization Rule:** Whenever a major research milestone, formula update, or new file is added to the project, keep `CLAUDE.md` updated so that Claude Code and Antigravity remain 100% synchronized.
4. **Antigravity (Review Thread, `--model gemini-4-neon-xhigh`):** Independent reviewer & red-team for Claude's outputs (replacing GPT/Codex since 2026-11-24, WORKPLAN §3); writes only to `internal_review/reviews/`. Antigravity manuscripts/documents are reviewed by a new Claude Opus thread.
5. **Manuscripts:** Antigravity maintains C1/J1 LaTeX in `papers/` (`C1_ICCE-TW_2027/`, `J1_IEEE_Access/`); every number must link to a file in `experiments/results/`.
6. **Two Machines, One Repo:** `C:\Users\ubvip\Documents\1 okadai\doctoral` (Windows PC) and `/home/vipkas/Documents/doctoral` (Linux) are separate clones of `github.com/avipfirdaus/doctoral`, synced only via git. Use the path of the machine you run on; `C:\...\doctoral\X` means `<repo root>/X`.
7. **Orchestration:** When dispatched by the Ghostex coordinator, follow `research_management/WORKPLAN.md` and the task brief in `research_management/task_specs/`; write cross-agent reports to `research_management/reports/`.
8. **Skills Sync:** `.agents/skills/` and `.claude/skills/` must stay identical; edit both together.
9. **Folder Structure & Versioning:** Follow `CLAUDE.md` §5 — slides (Claude) in `presentations/` (`proposal/`, `progress_report/`, `notes/`, `generators/`), diagrams in `figures/`, shared code in `scripts/`, data in `data/`; name evolving files `<Topic>_v<N>_<YYYY-MM-DD>.<ext>`; a new version is a new file; move superseded versions to `_archive/<same path>/`; never delete.
