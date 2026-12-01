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

2. **Create the file first.** Every later step needs `$f` to exist:

   ```bash
   command -v claude >/dev/null || { echo "claude CLI not found"; exit 1; }
   f="$(mktemp "${TMPDIR:-/tmp}/handoff-XXXXXX.md")"   # mode 0600
   trap 'rm -f "$f"' EXIT                               # drop it when the shell ends
   ```

   If `claude` is missing, stop and tell the user. Do not do the work here
   instead.

3. **State.** Write into `$f` four things: the goal, what is done, what was
   ruled out and why, what is next. Keep rulings with their date and who made
   them.

4. **Pointers.** List every file, commit, issue, PR and doc the next agent
   needs, as paths or URLs. Do not copy what already lives in specs, plans,
   issues, commits or diffs. Link it. Check that each path exists before
   listing it.

5. **Suggested skills.** Add a "suggested skills" section naming which skills
   the next agent should call, and when. Name only skills that exist in this
   repository or the session's skill list.

6. **Redact, twice.** First read `$f` yourself and strip API keys, passwords,
   tokens, capture tokens, emails, phone numbers and other personal details.
   Then run the pattern check as a gate:

   ```bash
   RX='(^|[^a-z])sk-[a-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16}|xox[baprs]-|eyJ[A-Za-z0-9_-]{10,}\.|://[^/ ]*:[^@ ]*@|dcp_|pk_(live|test)_|bearer +[a-z0-9._-]{8,}|(api[_-]?key|secret|passw(or)?d|pwd|token|x-[a-z]+-key|key)[=:] *[A-Za-z0-9._/+-]{6,}|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[a-z]{2,}|\+?[0-9][0-9 ().-]{8,}[0-9]'
   if grep -nEi "$RX" "$f"; then echo "REVIEW the lines above, fix them, rerun"; exit 1; fi
   ```

   A hit means review that line: remove the value or replace it with a pointer
   to where it lives. Ordinary words such as "tokenizer" do not hit. The grep
   is a backstop, not proof of a clean file, so the read-through comes first.

7. **Size.** The launch passes the whole file as one argument, and Linux caps
   one argument near 128 KiB:

   ```bash
   [ "$(wc -c < "$f")" -lt 100000 ] || { echo "handoff too large, trim it to pointers"; exit 1; }
   ```

8. **Launch.** Give it a short descriptive name so it can be found in
   `claude agents`. Capture the output and the exit code:

   ```bash
   out="$(claude --bg --name "<short task name>" -- "$(cat "$f")" 2>&1)"; rc=$?
   echo "$out"; [ "$rc" -eq 0 ] || { echo "launch failed, rc=$rc"; exit 1; }
   ```

   Check `claude agents` for the same name first so a second run does not
   start a duplicate. On any failure report the failure, never a name.

9. **Confirm.** Tell the user the agent's name and the id `claude --bg`
   printed, and that they can watch it with `claude agents`. Nothing else.

## Known limit

The handoff text rides in the process arguments, so another local user could
read it with `ps` while the launch runs. The 0600 file mode does not cover
that. Redaction is the only guard. A safer launch passes a one-line prompt
("Read <file> and continue") and keeps the content in the 0600 file; that
departs from the literal `$(cat)` form, so use it only when the user asks.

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
