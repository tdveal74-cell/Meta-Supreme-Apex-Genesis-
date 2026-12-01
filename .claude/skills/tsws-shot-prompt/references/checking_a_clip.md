# Checking a clip

Moved verbatim from SKILL.md of tsws-shot-prompt (lines 63 to 73 of the pre-split file). Read before reporting on any generated take.

## Checking a clip

These checks come from the clip acceptance list of the SH020 job of 2026-10-30. On 2026-10-31 the first and last frame checks and the drift scan ran on three real takes on the owned lane (the section below and the job record), the by-eye checks ran on contact sheets and crops, and continuous playback has not been judged by anyone.

- Get the take here and record its sha256, size, duration, frame rate and whether it has audio.
- Extract the first, middle and last frames. Run `align_still.py` on each against the native frame and read its "plain resize" lines, which come before any fit and measure the camera; the "after affine alignment" lines remove a camera shift by construction and cannot show drift. For a locked shot, the skyline registration matches the native master within 0.5 px, the bound the manifest measured inside SH020, SH070 and SH100. The script was written for stills, and this use of it is unverified.
- Check that the first and last frames match the two accepted stills.
- Every person keeps one mask and one hairstyle on every frame, and nobody appears or vanishes inside the frame. Recheck the times where the manifest logged defects; for SH020 those are the foreground masks at 0, 3.0 and 3.5 s, the beige-coat face at 5.0, 6.0 and 7.0 s and the hair and mask edges at 7.0 and 7.7 s.
- Apply the realism gate as for a still, and record each defect with its time.
- If a take is almost right, keep both stills and the prompt, change one variable only, and record the change.
- A take is not accepted until Tee has watched it end to end. Passing the checks above only shows they ran. Report the take as pending his viewing until he says otherwise.
