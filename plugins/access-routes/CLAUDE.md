# access-routes — CLAUDE.md

A skill-only plugin: `skills/access-routes/SKILL.md` holds the method and `template.md` the empty rule file a project copies. Tracking issue: #63.

## Maintenance

- The four conditions for moving to the next route appear in `SKILL.md` and in `template.md`. Change both together.
- The dimensions are a list to choose from, not a fixed set (decided on #63, 2026-12-22). A new one goes in when a project shows a difference that the list cannot express.
- Keep project content out: the routes and measurements of a project stay in its own repository. The projects named in `SKILL.md` are examples.
- No hook. A reminder when a project adds a new route was considered on #63 and left out, because a program cannot tell reliably that a change adds one.
