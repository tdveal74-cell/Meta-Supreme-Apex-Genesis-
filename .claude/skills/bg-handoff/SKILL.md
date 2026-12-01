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

2. **Create the file first.** Each Bash call is a fresh shell, so nothing but
   the file path carries over. Derive the path from the task name so every later
   step can bind the same `f` again:

   ```bash
   command -v claude >/dev/null || { echo "claude CLI not found, stop"; false; }
   name="<short task name>"
   f="${TMPDIR:-/tmp}/handoff-$(printf %s "$name" | tr -c 'A-Za-z0-9' '-').md"
   (umask 077; : > "$f"); ls -l "$f"        # must show -rw-------
   ```

   If `claude` is missing, stop and tell the user. Do not do the work here
   instead. No cleanup trap: the file must survive until the launch has worked.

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

6. **Redact by reading.** Read `$f` yourself and strip API keys, passwords,
   tokens, capture tokens, emails, phone numbers, addresses and other personal
   details. Replace each with a pointer to where the value lives. The pattern
   gate in step 7 is a backstop with known gaps (below), so this read comes
   first and counts as the first of the two passes.

7. **Gate and launch, in one call.** The launch only runs if both gates pass,
   so a skipped check cannot reach it. Rebind `name` and `f` as in step 2:

   ```bash
   name="<short task name>"
   f="${TMPDIR:-/tmp}/handoff-$(printf %s "$name" | tr -c 'A-Za-z0-9' '-').md"
   RX='(^|[^a-z])sk[-_][a-z0-9_-]{8,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_|glpat-|npm_[A-Za-z0-9]{20,}|hf_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{20,}|SG\.[A-Za-z0-9_-]{16,}|AKIA[0-9A-Z]{16}|xox[baprs]-|eyJ[A-Za-z0-9_-]{10,}\.|://[^/ ]*:[^@ ]*@|dcp_|pk_(live|test)_|BEGIN [A-Z ]*PRIVATE KEY|bearer[: ]+[a-z0-9._-]{8,}|(^|[^a-z0-9_-])([a-z0-9]+[_-])*(secret|passw(or)?d|pwd|token|key)[a-z_]*["'"'"']? *[=:] *["'"'"']?[A-Za-z0-9._/+-]{6,}|[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+\.[a-z]{2,}|\+[0-9][0-9 ().-]{8,}[0-9]|\(?[0-9]{3}\)?[ .-][0-9]{3}[ .-][0-9]{4}\b|[0-9]{3}-[0-9]{2}-[0-9]{4}|[0-9]{4}[ -][0-9]{4}[ -][0-9]{4}[ -][0-9]{4}'
   hits="$(grep -nEi "$RX" "$f" | cut -d: -f1 | tr '\n' ' ')"
   size="$(wc -c < "$f" | tr -d ' ')"
   if [ -n "$hits" ]; then echo "GATE FAIL, review lines: $hits"
   elif [ "$size" -ge 100000 ]; then echo "GATE FAIL, $size bytes, trim it to pointers"
   elif claude agents --json 2>/dev/null | grep -qF "$name"; then echo "GATE FAIL, an agent named $name exists"
   else
     out="$(claude --bg --name "$name" -- "$(cat "$f")" 2>&1)"; rc=$?
     echo "$out"; echo "launch rc=$rc"
     [ "$rc" -eq 0 ] && rm -f "$f"
   fi
   ```

   A hit means review that line: remove the value or point to where it lives,
   then rerun this step. Line numbers print, never the line, so a secret is
   not echoed again. The size gate exists because Linux caps one argument near
   128 KiB. On any failure report the failure, never a name. The file stays
   after a failed launch, so a retry needs no rewrite.

8. **Confirm.** Tell the user the agent's name and the id `claude --bg`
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
