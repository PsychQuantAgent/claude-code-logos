---
name: access-routes
description: |
  Describe the different ways a project can reach the same outside system (read its files, script
  the app, drive its window, talk to the server, call a vendor API) and decide when a call may
  fall back from one way to the next. Use when a project has or is adding a second way to reach
  the same thing, when writing or reviewing fallback rules, or when a numbered list of paths no
  longer has a place for a new one. Triggers on: "fallback order", "which way should this tool
  use", "add another backend", "AppleScript or API", "local or online", "retry another way",
  "access paths", "備援", "換一條路", "本機還是線上", "多一種做法", "存取路徑", "存取路線".
---

# Access routes

One outside system can often be reached in several ways, and each needs different permissions, produces slightly different results and fails differently. This skill gives them one vocabulary, a rule for falling back, and a [template](template.md) for the project's own rule file.

- A **route** is one way to reach the system, described by a value on each dimension the project uses.
- A **route chain** is the ordered list of routes for one kind of operation, with the conditions for moving along it.
- A **kind of operation** is one or more operations that take the same routes in the same order, for example "reads" or "creating a draft".
- A **move** is going to another route because the earlier one did not do the work. Two routes used one after the other as steps of the same work are not a move; write them as "`D1·I4`, then `D1·I3` (steps)". Trying the same route again is a retry and is outside this skill, except that an unknown result is not retried either.

Say "route", not "path": in most code "path" already means a file path.

The method is shared. The routes, the table of moves and the measurements belong to the project and stay in its repository.

## When it is worth it

Use it when there are at least two routes to the same system. With one route there is nothing to describe: say so and stop.

## Tasks

Create these with TaskCreate before starting, one per row; skip none.

| # | subject | Kind |
|---|---|---|
| 1 | List every route the project has now, from its code and not from memory | mechanical |
| 2 | Choose the dimensions and give each value a code | judgment |
| 3 | For each kind of operation, decide between a chain and choosing before the first attempt | judgment |
| 4 | **Test every move against the four conditions (most important step)** | judgment |
| 5 | Fill in the template and mark what has not been built or tested | mechanical |
| 6 | Run the checklist at the end | verification |

When a rule file already exists and one route or one move is being added, do tasks 1, 4, 5 and 6 for that addition.

## 1. List the routes

Read the code that talks to the system. For each route note what it touches, what permission it needs, which operations use it, how it fails, and what it does besides the work, such as opening an app or blocking for a long time. Include a route that only an agent or a maintainer's script uses, such as controlling the screen. Mark a route that is planned but not built. Leave out unused code and ideas that were rejected.

List the moves the code already makes as well, with file and line, including those hidden in an `else` branch or an ignored error.

## 2. Choose dimensions and codes

Pick from this list. Use a dimension only if it tells at least two of the project's routes apart, or if a move depends on it. When one dimension always follows from another, keep the one that readers use to tell the routes apart, and keep the other only if a move depends on it.

| Dimension | Question | Example values |
|---|---|---|
| Data source | Which copy of the data? | the local copy, the server |
| Interface | Through what? | files or database, app scripting, the app's window, hand-off to the system, a generic protocol, a vendor API |
| Scope | How much can one call on this route cover at most? | one account, all accounts |
| Executor | Who runs it? | the shipped program, the calling agent |
| Identity | Whose login or authority does it act with? | nobody's, the user's own session, a separate credential, an OAuth grant |

If two routes differ in a way that none of these shows, first ask whether it is a dimension or a property. A property, such as how fresh the data is, which form of identifier the route accepts, or that it only reads, goes in the routes table. Identifier forms deserve attention: a route that receives an id in another route's form finds nothing, and the program may take that for "no such item". Add a dimension of the project's own only when the routes cannot be told apart without it, and say what question it answers.

How much the caller asked for, and how risky the target is, describe the request and not the route.

**Codes.** One letter per dimension and a number per value: `D1`, `I3`. A route is written `D1·I3`, with the words beside it the first time.

- The number is a label, not a priority.
- A new value goes at the end. Nothing is renumbered.
- Each list of values is closed. Something that does not fit is added to the rule file before it is built.
- List only the combinations that exist.

## 3. Chain, or choose first

An operation with one route needs neither: write "only `D1·I1`". For the others, ask what a failed attempt leaves behind.

- **Nothing that matters** (reading a local file, a check that refuses before it writes): a chain is possible. Order the routes and go to section 4.
- **Something that matters** (a visit the site records, a login attempt that counts toward a lockout, a message that may have been sent): there is no chain. Choose the route before the first attempt, and stop if it fails.

A route picked once at startup, because a permission is present or missing, still counts as a move for every operation that then takes the other route: the caller sees the same difference.

Choosing by a property of the **target**, such as the risk of a web site or the type of an account, is a step of its own that comes before the chain.

## 4. When a call may move to the next route

⚠️ This is the step that prevents doing something twice or with the wrong authority. All four conditions must hold:

1. **The earlier attempt changed nothing and left no trace that matters.** A write has four outcomes: done, not done, partly done, unknown. Only "not done" qualifies. On "partly done", such as a batch that stopped halfway, report which items were done. On "unknown", such as a timeout after the request was sent, stop and say where to look. Never redo it on another route.
2. **The next route gives the same result.** Judge by what the operation promises its callers: every argument is honoured, and every promised field has the same name and meaning. A difference that is documented for callers and named in the result is allowed; being slower is allowed. If the next route would ignore an argument or leave out something promised without saying so, fail and say what.
3. **Nobody named the route.** A route named by the caller or by a policy is kept.
4. **The next route does not have more authority**, unless the user set it up or approved it for this purpose. Do not try to rank permissions: a route has more authority when it needs any login, credential or system permission that the earlier one did not. A permission the user granted for this fallback, or whose request says it is for this, counts as approved.

The conditions decide whether a move may be **added to the project's table**. They do not permit a move by themselves: a move that is not in the table is not made.

**A move the code already makes that fails a condition** still goes in the table, with the status "in the code, fails condition N". Do not leave it out and do not mark it as in use. Tell the user and propose an issue for each; changing the code is a separate piece of work.

**Example, allowed.** Suppose creating a mail draft writes to the local store first. When the mail app is not running, the program checks that before writing anything, and moves to the server over IMAP. Nothing changed, the draft is the same, no route was named, and the user configured that account beforehand.

**Example, in the code and failing condition 2.** `list_notes` reads a database, and falls back to app scripting without the needed permission. The fallback ignores the `pinned` filter and reads one folder instead of all. The answer looks normal and is wrong.

**Example, not allowed.** Sending over SMTP ends with a dropped connection. The outcome is unknown, so the program reports that and says to look in the sent mailbox. It does not send through the mail app.

**Example, not allowed.** A web page refuses a headless browser. Opening it in the user's signed-in browser would act with the user's identity, and the first visit is already recorded. Choosing between the two belongs before the first visit.

## 5. Write the rule file

Copy [template.md](template.md) into the project, for example as `.claude/rules/access-routes.md`, and fill in every section. If an older numbering exists, keep a table from the old numbers to the routes; do not rewrite old issues and commits. Without one, delete that section.

An agent that controls the screen is a route run by the agent. A shipped program cannot count on it, so it is not a fallback of that program.

## Checklist

Fix the file if any answer is no.

- [ ] Every route the code uses is in the table, and every route in the table is in the code or marked as not built.
- [ ] Every dimension tells two routes apart, or a move depends on it.
- [ ] Every code is explained in words where it first appears.
- [ ] Every kind of operation has a chain, says that its route is chosen before the first attempt, or says that it has only one route.
- [ ] Every move in the table names the operation, the condition, and whether it is built.
- [ ] Every move meets all four conditions, or is marked with the condition it fails and has been reported to the user.
- [ ] For every move, the arguments and promised fields were compared one by one, in the code.
- [ ] The file says what happens on an unknown result.
- [ ] Every route says how it fails and whether anyone would notice.
- [ ] What has not been tested is marked as not tested.

## What this rests on

The author's experience in one project and two trial fills; no published research.

- [PsychQuant/che-apple-mail-mcp](https://github.com/PsychQuant/che-apple-mail-mcp/blob/main/.claude/rules/access-routes.md) replaced a numbered list of five paths with this description. It is a complete example, in Chinese.
- The first version of the method was filled in for [OptimalBrowser/optimal-browser](https://github.com/OptimalBrowser/optimal-browser) as a reading exercise. Two of its four fixed dimensions said nothing there, and it had no place for identity, so the method was changed ([#63](https://github.com/PsychQuantAgent/claude-code-logos/issues/63)). That project has not adopted it.
- An agent then filled in the second version for [PsychQuant/che-apple-notes-mcp](https://github.com/PsychQuant/che-apple-notes-mcp) from its source, without running it. It found fallbacks that give a different result without saying so, and about a dozen unclear places in this text, which were rewritten. That project has not adopted it either.

The rewritten text has not been tried again.

## Testable claim

In a project that keeps this file, a new way to reach the system gets a place without renumbering, and no operation is done twice because of a fallback. This has not been measured.
