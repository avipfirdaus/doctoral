# AGENTS.md — Unified Context for Antigravity, Claude Code, & AI Coding Agents

> Disinkronkan 2026-11-25: Sinkronisasi peran agen per WORKPLAN v2 (§3) dan CLAUDE.md §7 (Antigravity review menggantikan GPT/Codex).
> **Single Source of Truth (`C:\Users\ubvip\Documents\1 okadai\doctoral`)**
> All AI agents working in this workspace MUST follow [CLAUDE.md](CLAUDE.md) and [MASTER_RESEARCH_PLAN.md](MASTER_RESEARCH_PLAN.md).

## Workspace File Output Rule
1. **Repository Root (`C:\Users\ubvip\Documents\1 okadai\doctoral\`):** Holds canonical documentation, presentations, and shared diagrams (`figures/`).
2. **Claude Code Dedicated Subfolder (`C:\Users\ubvip\Documents\1 okadai\doctoral\experiments\`):** When Claude Code creates new experimental scripts, benchmark logs, or intermediate figures, it MUST write them to `experiments/scripts/`, `experiments/results/`, or `experiments/figures/` unless explicitly asked by `@avip` to edit a root file.
3. **Antigravity (Penulisan):** Writes and updates canonical root documents (Markdown) and manuscripts in `papers/`. It does NOT create `.pptx` or images. **All `.pptx` presentations and all images/diagrams (PNG/SVG, `presentations/`, `figures/`) are made by Claude** (decided 2026-11-10). Antigravity embeds Claude's figures into documents/papers by path.
4. **Antigravity (Review Thread, `--model gemini-4-neon-xhigh`):** Acts as the **independent reviewer & red-team** (math, code, citations/DOIs, mock IEEE reviews) evaluating Claude's results (replacing GPT/Codex since 2026-11-24, WORKPLAN §3). Read-only everywhere except `internal_review/` (reports in `internal_review/reviews/`). Manuscripts/documents produced by Antigravity are reviewed by an independent Claude Opus thread. (GPT/Codex is retired and only finishes legacy tasks in flight). Proposed fixes are applied by Claude (code) or Antigravity (documents), never by the reviewer itself.
5. **Manuscripts:** C1/J1 LaTeX lives in `papers/` (maintained by Antigravity). Every number must cite a file in `experiments/results/`.

## Path Mapping
The project exists as **two separate clones of the same git repository** (`github.com/avipfirdaus/doctoral`) on two machines: `C:\Users\ubvip\Documents\1 okadai\doctoral` on the Windows PC and `/home/vipkas/Documents/doctoral` on the Linux machine. They are NOT the same folder and are synced only via git (`pull`/`push`). Use the path of the machine you are running on (never create `C:\...` on Linux or `/home/...` on Windows). Paths written as `C:\...\doctoral\X` in older documents mean `<repo root>/X` on either machine. Before starting work, check `git status` / `git log -1`; changes made on one machine are invisible on the other until committed and pushed by `@avip`.

## Multi-Agent Orchestration (Ghostex)
- A Claude coordinator session in Ghostex dispatches work to Claude, Antigravity writing (`antigravity`), and Antigravity review (`gemini-4-neon-xhigh`) threads (WORKPLAN §3).
- Shared brief: [`research_management/WORKPLAN.md`](research_management/WORKPLAN.md) (roles, standing instructions, work packages WP1–WP8, approval gates). Task briefs: `research_management/task_specs/`. Live status: `research_management/STATUS.md`. Cross-agent reports: `research_management/reports/`.
- No agent reviews its own work. No commit, push, email, upload, or venue submission without explicit approval from `@avip`.
- Skills exist in two identical copies: `.claude/skills/` (Claude) and `.agents/skills/` (Antigravity). Change both together and verify with `diff -r .claude/skills .agents/skills`.
- Read-only inputs for every agent also include `literature/` (older literature drafts; they use Hamming similarity and must be aligned to Jaccard before reuse) and the root `.pptx` decks.

## Folder Structure & Versioning (all agents)
Follow [`CLAUDE.md` §5](CLAUDE.md): one home per file type (`data/`, `scripts/`, `figures/`, `presentations/`, `papers/`, `experiments/`, `internal_review/`, `research_management/`), canonical docs only at root, names `<Topic>_v<N>_<YYYY-MM-DD>.<ext>`, a new version is a new file (never overwrite), superseded versions go to `_archive/<same path>/` via `git mv`, and only `@avip` deletes anything. Scripts use repo-relative paths.
