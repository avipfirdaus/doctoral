# AGENTS.md — Unified Context for Antigravity, Claude Code, & AI Coding Agents

> **Single Source of Truth (`C:\Users\ubvip\Documents\1 okadai\doctoral`)**
> All AI agents working in this workspace MUST follow [CLAUDE.md](CLAUDE.md) and [MASTER_RESEARCH_PLAN_FOR_CLAUDE.md](MASTER_RESEARCH_PLAN_FOR_CLAUDE.md).

## Workspace File Output Rule
1. **Repository Root (`C:\Users\ubvip\Documents\1 okadai\doctoral\`):** Holds canonical documentation, presentations, and shared diagrams (`figures/`).
2. **Claude Code Dedicated Subfolder (`C:\Users\ubvip\Documents\1 okadai\doctoral\claude_workspace\`):** When Claude Code creates new experimental scripts, benchmark logs, or intermediate figures, it MUST write them to `claude_workspace/scripts/`, `claude_workspace/outputs/`, or `claude_workspace/figures/` unless explicitly asked by `@avip` to edit a root file.
3. **Antigravity:** Writes and updates canonical root documents (Markdown) and manuscripts in `papers/`. It does NOT create `.pptx` or images. **All `.pptx` presentations and all images/diagrams (PNG/SVG, `presentations/`, `figures/`) are made by Claude** (decided 2026-11-10). Antigravity embeds Claude's figures into documents/papers by path.
4. **GPT / Codex:** Acts as the **independent reviewer & red-team** (math, code, citations/DOIs, mock IEEE reviews). Read-only everywhere except `codex_workspace/` (reports in `codex_workspace/reviews/`). Proposed fixes are applied by Claude (code) or Antigravity (documents), never by the reviewer itself.
5. **Manuscripts:** C1/J1 LaTeX lives in `papers/` (maintained by Antigravity). Every number must cite a file in `claude_workspace/outputs/`.

## Path Mapping
The project exists as **two separate clones of the same git repository** (`github.com/avipfirdaus/doctoral`) on two machines: `C:\Users\ubvip\Documents\1 okadai\doctoral` on the Windows PC and `/home/vipkas/Documents/doctoral` on the Linux machine. They are NOT the same folder and are synced only via git (`pull`/`push`). Use the path of the machine you are running on (never create `C:\...` on Linux or `/home/...` on Windows). Paths written as `C:\...\doctoral\X` in older documents mean `<repo root>/X` on either machine. Before starting work, check `git status` / `git log -1`; changes made on one machine are invisible on the other until committed and pushed by `@avip`.

## Multi-Agent Orchestration (Ghostex)
- A Claude coordinator session in Ghostex dispatches work to Claude, Antigravity (`antigravity`), and GPT/Codex (`codex`) threads.
- Shared brief: [`orchestration/COORDINATOR_BRIEF.md`](orchestration/COORDINATOR_BRIEF.md) (roles, standing instructions, work packages WP1–WP8, approval gates). Task briefs: `orchestration/briefs/`. Live status: `orchestration/STATUS.md`. Cross-agent reports: `orchestration/reports/`.
- No agent reviews its own work. No commit, push, email, upload, or venue submission without explicit approval from `@avip`.
- Skills exist in two identical copies: `.claude/skills/` (Claude) and `.agents/skills/` (Antigravity/Codex). Change both together and verify with `diff -r .claude/skills .agents/skills`.
- Read-only inputs for every agent also include `feynman/` (older literature drafts; they use Hamming similarity and must be aligned to Jaccard before reuse) and the root `.pptx` decks.

## Folder Structure & Versioning (all agents)
Follow [`CLAUDE.md` §5](CLAUDE.md): one home per file type (`data/`, `scripts/`, `figures/`, `presentations/`, `papers/`, `claude_workspace/`, `codex_workspace/`, `orchestration/`), canonical docs only at root, names `<Topic>_v<N>_<YYYY-MM-DD>.<ext>`, a new version is a new file (never overwrite), superseded versions go to `_archive/<same path>/` via `git mv`, and only `@avip` deletes anything. Scripts use repo-relative paths.
