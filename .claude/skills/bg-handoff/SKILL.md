---
name: bg-handoff
description: Hand a heavy session off to a fresh background agent. Asks what the next session is for, compresses the conversation into a redacted handoff file of state and pointers, then launches it with claude --bg under a findable name. Runs only when named, because it starts a new agent.
disable-model-invocation: true
---

# bg-handoff

A long session drifts into the dumb zone. A fresh agent starts sharp. This
skill compresses the current conversation into exactly what the next agent
needs, saves it to a temp file and launches it as a named background agent.
The user keeps working in the current session.

Never start the work yourself. Never paste a whole file. Never keep a secret in
the summary. Deliver one handoff file, one background agent running, its name.

## Steps

1. **Focus.** Ask the user in one line what the next session is for. Tailor
   everything below to the answer. If they do not know yet, write a general
   state handoff and say so in its first line.

2. **State.** Write down four things: the goal, what is done, what was ruled
   out and why, what is next. Keep rulings with their date and who made them.

3. **Pointers.** List every file, commit, issue, PR and doc the next agent
   needs, as paths or URLs. Do not copy what already lives in specs, plans,
   issues, commits or diffs. Link it. Check that each path exists before
   listing it.

4. **Suggested skills.** Add a "suggested skills" section naming which skills
   the next agent should call, and when. Name only skills that exist in this
   repository or the session's skill list.

5. **Redact, twice.** Strip API keys, passwords, tokens, capture tokens,
   emails, phone numbers and other personal details. Read the finished file
   once for secrets, then run a pattern check before launching:

   ```bash
   grep -nEi 'api[_-]?key|secret|passw|token|bearer|sk-[a-z0-9]|dcp_|@[a-z0-9.-]+\.[a-z]{2,}' "$f"
   ```

   Any hit is removed or replaced with a pointer to where the value lives. The
   summary becomes the next agent's prompt, so it must be safe to read aloud.

6. **Save.** Write the file to the OS temp folder:

   ```bash
   f="$(mktemp "${TMPDIR:-/tmp}/handoff-XXXXXX.md")"
   ```

7. **Launch.** Give it a short descriptive name so it can be found in
   `claude agents`:

   ```bash
   claude --bg --name "<short task name>" -- "$(cat "$f")"
   ```

   If `claude --bg` is not available in this environment, stop and say so.
   Do not fall back to doing the work in this session.

8. **Confirm.** Tell the user the agent's name and that they can watch it with
   `claude agents`. Nothing else.

## Handoff file shape

```
# Handoff: <short task name>
Next session is for: <one line>

## Goal
## Done
## Ruled out, and why
## Next
## Pointers
## Suggested skills
```

Prose in each section, no pasted content. House rules from CLAUDE.md apply to
the file: no em or en dashes, no placeholder brackets left behind.
