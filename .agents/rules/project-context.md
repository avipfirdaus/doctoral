---
trigger: always_on
---

# Unified Project Context & Claude Synchronization Rule

1. **Single Source of Truth:** Always read and obey `CLAUDE.md` and `MASTER_RESEARCH_PLAN_FOR_CLAUDE.md` in `C:\Users\ubvip\Documents\1 okadai\doctoral`.
2. **File Output Location:**
   - All project files must reside within `C:\Users\ubvip\Documents\1 okadai\doctoral`.
   - **Claude Code** saves new experimental scripts, outputs, and intermediate figures inside `C:\Users\ubvip\Documents\1 okadai\doctoral\claude_workspace\` (`scripts/`, `outputs/`, `figures/`) unless explicitly instructed by the user to overwrite a root canonical file.
   - **Antigravity** saves and updates canonical root documents, presentations, and figures in `C:\Users\ubvip\Documents\1 okadai\doctoral` (and `C:\Users\ubvip\Documents\1 okadai\doctoral\figures`).
3. **Synchronization Rule:** Whenever a major research milestone, formula update, or new file is added to the project, keep `CLAUDE.md` updated so that Claude Code and Antigravity remain 100% synchronized.
