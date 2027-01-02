"use client";
import { Decision } from "../command-center/DecisionDesk";

import { FormEvent, useCallback, useEffect, useMemo, useRef, useState } from "react";
import { API_BASE, PRESENCE_BASE } from "@/lib/api-base";
import { useAudioPlayback } from "@/components/presence/useAudioPlayback";
import type { AudioMessage } from "@/lib/presence/protocol";

type Role = "you" | "devon" | "system";

type ChatMessage = {
  id: number;
  role: Role;
  text: string;
  chips?: string[];
};

type PendingApproval = {
  taskId: string;
  requestId: string;
  token: string;
  title: string;
};

/** An irreversible call DEVON stopped to ask about, mid-turn.
 *
 * `handle` is opaque and server-held: it names a call DEVON proposed, and
 * nothing a client can compute. Echo it back to run that exact call and
 * nothing else. Single use, fifteen minutes, this conversation only. */
type PendingConfirm = {
  handle: string;
  tool: string;
  detail: string;
  args: Record<string, unknown>;
};

/** One event off the /act/stream wire. */
type TurnEvent = {
  type: string;
  [key: string]: unknown;
};

type IntelligenceStatus = {
  provider: string;
  model: string;
  simulated: boolean;
};

const TOKEN_KEY = "devon-chat-token";
const EMAIL_KEY = "devon-chat-email";

// Host only, for the failure message below. The full base is already printed on
// the page, so this reveals nothing new.
const API_HOST = (() => {
  try {
    return new URL(API_BASE).host;
  } catch {
    return API_BASE;
  }
})();

function errorMessage(value: unknown): string {
  // A fetch that never completed rejects with a TypeError, and the browser's own
  // wording for it is uselessly bare: Safari says "Load failed", Chrome says
  // "Failed to fetch". Neither hints that the request never left the tab, so on
  // 2026-08-27 a CORS allowlist missing this origin read on screen as though a
  // credential had been rejected. Errors we raise ourselves carry the API's own
  // detail and are plain Errors, which makes the type a clean line between
  // "could not reach the API" and "the API answered no".
  if (value instanceof TypeError) {
    return `Could not reach the API at ${API_HOST}. The request never completed, so this is a network, DNS or CORS problem rather than a rejected email or password.`;
  }
  if (value instanceof Error) return value.message;
  return String(value);
}

async function readApiError(response: Response): Promise<string> {
  try {
    const body = await response.json();
    if (typeof body?.detail === "string") return body.detail;
    return JSON.stringify(body);
  } catch {
    return `${response.status} ${response.statusText}`;
  }
}

/**
 * Talk to DEVON: one input, voice in and voice out, and he acts while he
 * answers.
 *
 * The default path is the Build 15 conversational loop,
 * POST /conversations/{id}/act/stream, which streams his work as it happens:
 * every tool call, every result, and the receipt id of any effect. Under
 * presence authority a read or a reversible write runs on Tee's word alone,
 * with no card and no waiting. Anything that cannot be walked back stops and
 * asks him here, in the same breath, and answering RESUMES the turn rather
 * than restarting it.
 *
 * "Ask the council" is kept as its own mode for deliberation, since that is a
 * different instrument: nine agents arguing, no hands. The loop can also reach
 * the council itself as a tool when it decides a question deserves one.
 *
 * Works on a phone: big targets, mic behind a tap.
 */
export function DevonChat({ onSession, onSignedOut, onSignedIn, onExpired }: { onSession?: (active: boolean) => void; onSignedOut?: () => void; onSignedIn?: () => void; onExpired?: () => void } = {}) {
  const [token, setToken] = useState("");
  useEffect(() => { onSession?.(Boolean(token)); }, [token, onSession]);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  // Recovery reuses `password` as the new password, because it is the same
  // thing the user is choosing either way. The key is separate and is never
  // persisted: it is a standing secret from the deployment environment, not a
  // session credential, so it lives only as long as the keystroke that spends it.
  const [recovering, setRecovering] = useState(false);
  const [recoveryKey, setRecoveryKey] = useState("");
  // The invite. Registration is closed unless the deployment holds
  // DEVON_REGISTRATION_KEY and the first sign-in presents it.
  const [inviteKey, setInviteKey] = useState("");
  const [authBusy, setAuthBusy] = useState(false);
  const [authError, setAuthError] = useState("");
  const [status, setStatus] = useState<IntelligenceStatus | null>(null);

  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [busy, setBusy] = useState(false);
  const [mode, setMode] = useState<"auto" | "ask" | "do" | "keep">("auto");
  const [pending, setPending] = useState<PendingApproval | null>(null);
  const [confirming, setConfirming] = useState<PendingConfirm | null>(null);
  const [turnId, setTurnId] = useState("");
  const conversationRef = useRef("");

  const [voiceOut, setVoiceOut] = useState(true);
  const [listening, setListening] = useState(false);
  const [voiceSupported, setVoiceSupported] = useState(false);

  const sequence = useRef(10);
  const endRef = useRef<HTMLDivElement | null>(null);
  const recognitionRef = useRef<any>(null);
  // DEVON's voice on this surface is the same clone /presence uses, streamed
  // from the presence service and decoded by the same tested player. It is not
  // the browser's speech synthesis: see primeVoice and speak below.
  const playback = useAudioPlayback();
  const unlockVoice = playback.unlock;
  const playChunk = playback.play;

  const voiceOutRef = useRef(voiceOut);
  voiceOutRef.current = voiceOut;
  const tokenRef = useRef(token);
  tokenRef.current = token;

  const authed = Boolean(token);

  const append = useCallback((role: Role, text: string, chips?: string[]) => {
    if (!text) return;
    sequence.current += 1;
    setMessages((current) => [...current, { id: sequence.current, role, text, chips }]);
  }, []);

  // iOS Safari will not speak from an async callback until the page has spoken
  // once inside a real user gesture. Every speak() below happens after an await
  // (a streamed reply, a finished task), so on iPhone the engine stayed locked
  // and DEVON was silent with no error anywhere: Tee reported it on 2026-08-27
  // with the ringer up, which is what ruled out the mute switch.
  //
  // Priming is one inaudible utterance spoken while the tap is still live. It
  // unlocks the engine for the rest of the page's life, and it is idempotent so
  // the tenth tap costs nothing.
  const voicePrimed = useRef(false);
  const primeVoice = useCallback(() => {
    // A browser will not start audio outside a real gesture, so every tap that
    // could lead to speech unlocks the context while the gesture is still live.
    // Moving this below an await puts it outside the gesture and iOS ignores it.
    void unlockVoice();
  }, [unlockVoice]);

  /**
   * Say something in DEVON's own voice.
   *
   * THE BREACH THIS ENDS. Until 2026-09-09 this called
   * `window.speechSynthesis`, preferred an en-GB voice named daniel or arthur,
   * and otherwise took ANY installed English voice. Tee opened /devon and DEVON
   * answered in a stock female browser voice. Three things were wrong and the
   * gender was the smallest: the voice was rented rather than owned, which the
   * estate's standing rule refuses with no exception path; the preferred branch
   * reached for a British male when DEVON is Southeastern US with a Southern
   * drawl; and the fallback had no floor, so who DEVON sounded like depended on
   * which machine was open.
   *
   * It now streams from the presence service, which holds CARTESIA_VOICE_ID and
   * the key. Same voice as /presence, decoded by the same player rather than a
   * second copy that can drift. Silence stays an acceptable failure: a chat that
   * cannot speak is worse than one that speaks in a stranger's voice only in the
   * sense that nobody has ever been embarrassed by silence.
   */
  const speak = useCallback(
    (text: string) => {
      if (!voiceOutRef.current) return;
      const clean = text.replace(/[*_#`>]/g, "").trim().slice(0, 1200);
      if (!clean || !tokenRef.current) return;
      void (async () => {
        try {
          const response = await fetch(`${PRESENCE_BASE}/tts`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
              Authorization: `Bearer ${tokenRef.current}`,
            },
            body: JSON.stringify({ text: clean }),
          });
          if (!response.ok || !response.body) return;
          const reader = response.body.getReader();
          const decoder = new TextDecoder();
          let buffer = "";
          for (;;) {
            const { done, value } = await reader.read();
            if (done) break;
            buffer += decoder.decode(value, { stream: true });
            let cut = buffer.indexOf("\n");
            while (cut >= 0) {
              const line = buffer.slice(0, cut).trim();
              buffer = buffer.slice(cut + 1);
              // One bad line must not silence the rest of the sentence.
              if (line) {
                try {
                  playChunk(JSON.parse(line) as AudioMessage);
                } catch {
                  // A chunk that will not parse is dropped, not fatal.
                }
              }
              cut = buffer.indexOf("\n");
            }
          }
        } catch {
          // Voice output is a convenience; silence is an acceptable failure.
        }
      })();
    },
    [playChunk],
  );

  // Restore a session and greet once.
  useEffect(() => {
    try {
      // localStorage so Tee signs in once per device, not once per visit.
      const saved =
        localStorage.getItem(TOKEN_KEY) || sessionStorage.getItem(TOKEN_KEY) || "";
      const savedEmail =
        localStorage.getItem(EMAIL_KEY) || sessionStorage.getItem(EMAIL_KEY) || "";
      if (saved) setToken(saved);
      if (savedEmail) setEmail(savedEmail);
    } catch {
      // Private browsing can refuse storage; the session just will not persist.
    }
    setVoiceSupported(
      typeof window !== "undefined" &&
        Boolean((window as any).SpeechRecognition || (window as any).webkitSpeechRecognition),
    );
    append(
      "devon",
      "DEVON online. Ask me anything, or tell me what needs doing. Reads run on my say-so, writes wait on yours.",
    );
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  useEffect(() => {
    const thread = endRef.current?.parentElement;
    if (thread) thread.scrollTop = thread.scrollHeight;
  }, [messages, pending]);

  const authedFetch = useCallback(
    (path: string, init?: RequestInit) =>
      fetch(`${API_BASE}${path}`, {
        ...init,
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
          ...(init?.headers || {}),
        },
      }),
    [token],
  );

  const clearSession = useCallback((expired = false) => {
    setToken("");
    setStatus(null);
    setConfirming(null);
    setPending(null);
    try {
      localStorage.removeItem(TOKEN_KEY);
      sessionStorage.removeItem(TOKEN_KEY);
    } catch {
      // Keep this instance signed out if storage is unavailable.
      return;
    }
    if (expired) onExpired?.(); else onSignedOut?.();
  }, [onExpired, onSignedOut]);

  // Once signed in, learn whether the mind is live or simulated, and say so.
  useEffect(() => {
    if (!token) return;
    let active = true;
    authedFetch("/intelligence/status")
      .then(async (r) => {
        if (active && r.status === 401 && tokenRef.current === token) {
          const current = localStorage.getItem(TOKEN_KEY) || sessionStorage.getItem(TOKEN_KEY);
          if (current === token) clearSession(true);
        }
        return r.ok ? ((await r.json()) as IntelligenceStatus) : null;
      })
      .then((data) => {
        if (active && data) setStatus(data);
      })
      .catch(() => undefined);
    return () => {
      active = false;
    };
  }, [token, authedFetch, clearSession]);

  async function signIn(event?: FormEvent) {
    event?.preventDefault();
    if (!email || !password || authBusy) return;
    // Sign-in is a gesture too, and the reply that follows it is the first
    // thing DEVON says. Priming here means the greeting is audible.
    primeVoice();
    setAuthBusy(true);
    setAuthError("");
    try {
      let response = await fetch(`${API_BASE}/auth/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });
      if (response.status === 401 && !inviteKey) {
        // A refused password on an existing account, or no account and no
        // invite. Either way, registering would only answer with the
        // deployment's registration policy, which is not what was asked.
        throw new Error(
          `${await readApiError(response)} New on this deployment? Enter the invite key to create the account.`,
        );
      }
      if (response.status === 401) {
        // No account yet and an invite in hand: create one, then sign in.
        const registered = await fetch(`${API_BASE}/auth/register`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            email,
            password,
            full_name: "Tee",
            registration_key: inviteKey || undefined,
          }),
        });
        if (!registered.ok && registered.status !== 409) {
          throw new Error(await readApiError(registered));
        }
        response = await fetch(`${API_BASE}/auth/login`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ email, password }),
        });
      }
      if (!response.ok) throw new Error(await readApiError(response));
      const data = await response.json();
      setToken(data.access_token);
      onSignedIn?.();
      try {
        localStorage.setItem(TOKEN_KEY, data.access_token);
        localStorage.setItem(EMAIL_KEY, email);
      } catch {
        // Storage refusal only costs persistence.
      }
      append("devon", "Signed in. I'm listening.");
    } catch (error) {
      setAuthError(errorMessage(error));
    } finally {
      setAuthBusy(false);
    }
  }

  async function resetPassword(event?: FormEvent) {
    event?.preventDefault();
    if (!email || password.length < 8 || !recoveryKey || authBusy) return;
    setAuthBusy(true);
    setAuthError("");

    // Deliberately not inside the try's success path: signIn() guards on
    // authBusy and would refuse to run while this call still owns the flag.
    let reset = false;
    try {
      const response = await fetch(`${API_BASE}/auth/password/reset`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          email,
          new_password: password,
          recovery_key: recoveryKey,
        }),
      });
      if (!response.ok) throw new Error(await readApiError(response));
      reset = true;
    } catch (error) {
      setAuthError(errorMessage(error));
    } finally {
      setAuthBusy(false);
    }

    if (reset) {
      // Drop the key the moment it has been spent. Nothing here writes it to
      // storage, and holding it in state after use buys nothing.
      setRecoveryKey("");
      setRecovering(false);
      await signIn();
    }
  }

  const runTask = useCallback(
    async (taskId: string) => {
      const response = await authedFetch(`/agent-tasks/${taskId}/run`, {
        method: "POST",
        headers: { "Idempotency-Key": `chat-${taskId}-${Date.now()}` },
        body: JSON.stringify({ max_steps: 20 }),
      });
      if (!response.ok) throw new Error(await readApiError(response));
      const result = await response.json();
      const task = result.task || {};
      const state = String(task.state || "");

      if (state === "waiting_approval") {
        const steps = task.plan?.steps || [];
        const step = steps[task.current_step] || null;
        const requestId = step?.approval_request_id || "";
        const title = step?.title || "an effectful step";
        if (result.approval_token && requestId) {
          setPending({ taskId, requestId, token: result.approval_token, title });
          const line = `This next move writes something real: ${title}. I need your ruling before I touch it.`;
          append("devon", line);
          speak(line);
        } else {
          append("system", "Waiting on an approval that was raised earlier for this task.");
        }
        return;
      }

      if (state === "completed") {
        const summary = String(task.final_summary || "Done.");
        append("devon", summary);
        speak(summary);
        return;
      }

      if (state === "failed" || state === "cancelled") {
        const reason = String(task.failure_reason || state);
        const line =
          state === "cancelled"
            ? `Understood. Standing down. ${reason}`
            : `That one didn't land: ${reason}`;
        append("devon", line);
        speak(line);
        return;
      }

      append("system", `Task ${state}: ${String(result.message || "")}`);
    },
    [append, authedFetch, speak],
  );

  const execute = useCallback(
    async (goal: string) => {
      const created = await authedFetch("/agent-tasks", {
        method: "POST",
        body: JSON.stringify({ goal }),
      });
      if (!created.ok) throw new Error(await readApiError(created));
      const task = await created.json();
      const stepTitles = (task.plan?.steps || [])
        .map((s: any) => String(s.title || ""))
        .filter(Boolean);
      const opener =
        stepTitles.length > 0
          ? `On it. ${stepTitles.length} step${stepTitles.length === 1 ? "" : "s"}: ${stepTitles.join(" → ")}. Running now.`
          : "On it.";
      append("devon", opener);
      speak(opener);
      await runTask(String(task.task_id));
    },
    [append, authedFetch, runTask, speak],
  );

  /** One conversation, reused for the session, so DEVON keeps his thread. */
  const ensureConversation = useCallback(async (): Promise<string> => {
    if (conversationRef.current) return conversationRef.current;
    const response = await authedFetch("/conversations", {
      method: "POST",
      body: JSON.stringify({ title: "DEVON live" }),
    });
    if (!response.ok) throw new Error(await readApiError(response));
    const created = await response.json();
    conversationRef.current = String(created.id || "");
    if (!conversationRef.current) throw new Error("no conversation id returned");
    return conversationRef.current;
  }, [authedFetch]);

  /**
   * Run one turn and narrate it as it happens.
   *
   * `confirmHandle` is set only when answering a question DEVON asked. It names
   * the stored call, so the resumed turn does exactly what he showed and the
   * steps before it are not run a second time.
   */
  const converse = useCallback(
    async (text: string, confirmHandle?: string) => {
      const conversationId = await ensureConversation();
      const response = await authedFetch(
        `/conversations/${conversationId}/act/stream`,
        {
          method: "POST",
          body: JSON.stringify(
            confirmHandle ? { content: text, confirm: confirmHandle } : { content: text },
          ),
        },
      );
      if (!response.ok) throw new Error(await readApiError(response));

      const reader = response.body?.getReader();
      if (!reader) throw new Error("this browser cannot read a streamed reply");
      const decoder = new TextDecoder();
      let buffer = "";
      let spoken = "";

      const handle = (event: TurnEvent) => {
        switch (event.type) {
          case "turn_started":
            setTurnId(String(event.turn_id || ""));
            break;

          case "turn_resumed":
            append("system", `Resuming, running ${String(event.tool || "")}.`);
            break;

          case "tool_started":
            // Narrated as it happens, so Tee watches the work rather than
            // waiting on a summary of it.
            append(
              "system",
              `${String(event.tool || "")}${event.why ? `: ${String(event.why)}` : ""}`,
            );
            break;

          case "tool_result": {
            const ok = Boolean(event.ok);
            const receipt = String(event.approval_request_id || "");
            const body = String(event.output || "").slice(0, 400);
            append(
              "system",
              `${ok ? "✓" : "✗"} ${String(event.tool || "")}${
                receipt ? ` · receipt ${receipt}` : ""
              }${body ? `\n${body}` : ""}`,
            );
            break;
          }

          case "tool_unknown":
            append("system", `No such tool: ${String(event.tool || "")}.`);
            break;

          case "refused":
            append("system", `Refused: ${String(event.detail || "blocked by policy")}`);
            break;

          case "tool_capped":
            append("system", String(event.detail || "That tool has hit its limit for this turn."));
            break;

          case "needs_confirmation":
            setConfirming({
              handle: String(event.confirm || ""),
              tool: String(event.tool || ""),
              detail: String(event.detail || ""),
              args: (event.arguments as Record<string, unknown>) || {},
            });
            spoken = "That one cannot be walked back. Confirm and I will run it.";
            append("devon", spoken);
            break;

          case "card_required":
            append("system", String(event.detail || "That needs an approval card."));
            break;

          case "halted":
            append("system", `Stopped: ${String(event.reason || "you said stop")}.`);
            break;

          case "step_limit":
            append("system", String(event.message || "Stopped at the tool limit for one turn."));
            break;

          case "answer":
            spoken = String(event.text || "");
            append("devon", spoken);
            break;

          case "error":
            append("system", String(event.message || "The turn failed."));
            break;

          default:
            break;
        }
      };

      try {
        for (;;) {
          const { done, value } = await reader.read();
          if (done) break;
          buffer += decoder.decode(value, { stream: true });
          const frames = buffer.split("\n\n");
          buffer = frames.pop() ?? "";
          for (const frame of frames) {
            const line = frame.split("\n").find((l) => l.startsWith("data: "));
            if (!line) continue;
            try {
              handle(JSON.parse(line.slice(6)) as TurnEvent);
            } catch {
              // A frame we cannot parse is not worth ending the turn over.
            }
          }
        }
      } finally {
        setTurnId("");
      }

      if (spoken) speak(spoken);
    },
    [append, authedFetch, ensureConversation, speak],
  );

  const ask = useCallback(
    async (question: string) => {
      const response = await authedFetch("/intelligence/ask", {
        method: "POST",
        body: JSON.stringify({ message: question }),
      });
      if (!response.ok) throw new Error(await readApiError(response));
      const data = await response.json();
      append("devon", String(data.response || ""), data.agents_consulted || []);
      speak(String(data.response || ""));
    },
    [append, authedFetch, speak],
  );

  /**
   * File a capture through the knowledge loop.
   *
   * THE GAP THIS CLOSES. `POST /api/v1/soul/propose` is the only caller of
   * `knowledge_loop.propose` in the estate, and until 2026-09-09 the only human
   * surface that reached it was the platform console, which needs a CurrentUser
   * JWT pasted into a field by hand. So the Cerebras enrichment lane wired in
   * PR #186 had never run once in production: not because nobody captures, but
   * because the surface Tee actually uses could not reach the endpoint. This
   * chat already holds a valid token, so capture belongs here.
   *
   * It proposes and stops. Approving needs DEVON_RULING_KEY, which no endpoint
   * ever returns, so the ruling stays where it was: with Tee, in the console.
   * Nothing here consumes the approval and nothing here writes soul.
   */
  const remember = useCallback(
    async (utterance: string) => {
      const response = await authedFetch("/soul/propose", {
        method: "POST",
        body: JSON.stringify({ text: utterance, kind: "lesson", area: null, layer: 5 }),
      });
      if (!response.ok) throw new Error(await readApiError(response));
      const body = await response.json();
      const approval = (body?.approval ?? {}) as Record<string, unknown>;
      const requestId = String(approval.request_id || "");
      const what = String(approval.what_happens || "");

      // what_happens carries the model's labelled gloss when enrichment ran, so
      // this is where Tee sees what Cerebras made of his words. Rendering the
      // raw field rather than a rewrite of it keeps that label attached.
      const lines = [
        `Held as ${requestId || "an unnumbered request"}. The ledger has the intent row; nothing is committed.`,
        what,
        "Approve it in the console. That needs the ruling key, which this chat never has.",
      ].filter(Boolean);
      append("devon", lines.join("\n\n"));
      speak("I have it held, waiting on your ruling. Nothing is committed.");
    },
    [append, authedFetch, speak],
  );

  const send = useCallback(
    async (raw?: string) => {
      const text = (raw ?? input).trim();
      if (!text || busy || pending || confirming || !token) return;
      // Before the first await, while this is still the tap's own task. Moving
      // it below any await puts it outside the gesture and iOS ignores it.
      primeVoice();
      setInput("");
      append("you", text);
      setBusy(true);
      try {
        // Four genuinely different instruments, not four phrasings of one.
        //
        //   ask   the council: nine agents deliberating, no hands
        //   do    a durable agent task, which outlives this conversation and
        //         waits on an emailed card if Tee walks away
        //   auto  the live loop: he answers and acts in one breath, on Tee's
        //         word alone, and can reach the council itself as a tool
        //   keep  a capture through the knowledge loop, held for Tee's ruling
        //
        // auto is the default because it is the one that behaves like a
        // colleague rather than a form.
        if (mode === "ask") {
          await ask(text);
        } else if (mode === "do") {
          await execute(text);
        } else if (mode === "keep") {
          await remember(text);
        } else {
          await converse(text);
        }
      } catch (error) {
        const line = `Hit a wall: ${errorMessage(error)}`;
        append("system", line);
        speak("I hit a wall on that one. The details are on screen.");
      } finally {
        setBusy(false);
      }
    },
    [append, ask, busy, pending, confirming, converse, execute, input, mode, primeVoice, remember, speak, token],
  );

  const sendRef = useRef(send);
  sendRef.current = send;

  async function decide(decision: "approve" | "refuse") {
    if (!pending || busy) return;
    const current = pending;
    setBusy(true);
    try {
      const response = await fetch(`${API_BASE}/devon/approvals/decide`, {
        method: "POST",
        headers: { "Content-Type": "application/json", Authorization: `Bearer ${token}` },
        body: JSON.stringify({
          request_id: current.requestId,
          token: current.token,
          decision,
        }),
      });
      if (!response.ok) throw new Error(await readApiError(response));
      setPending(null);
      if (decision === "approve") {
        append("devon", "Ruling received. Executing.");
      }
      await runTask(current.taskId);
    } catch (error) {
      append("system", `Approval flow failed: ${errorMessage(error)}`);
    } finally {
      setBusy(false);
    }
  }

  /** Answer the question DEVON asked, and resume the same turn. */
  async function confirmAction(agree: boolean) {
    if (!confirming || busy) return;
    const current = confirming;
    setConfirming(null);
    if (!agree) {
      append("you", "No.");
      append("devon", "Left alone.");
      return;
    }
    append("you", "Yes, go ahead.");
    setBusy(true);
    try {
      await converse("Yes, go ahead.", current.handle);
    } catch (error) {
      append("system", `That confirmation did not land: ${errorMessage(error)}`);
    } finally {
      setBusy(false);
    }
  }

  /**
   * Stop the running turn.
   *
   * Narrow and honest on purpose: no FURTHER effect runs in this turn. It
   * cannot undo one that already completed, and saying so is better than a
   * button that implies an undo.
   */
  async function halt() {
    if (!turnId || !conversationRef.current) return;
    try {
      await authedFetch(`/conversations/${conversationRef.current}/halt`, {
        method: "POST",
        body: JSON.stringify({ turn_id: turnId, reason: "Tee said stop" }),
      });
    } catch {
      // A stop that does not reach him is reported by the turn itself.
    }
  }

  function toggleMic() {
    if (!voiceSupported) return;
    // Reaching for the mic is the clearest signal yet that this is a spoken
    // exchange, and it is a tap, so it is a free chance to unlock the engine.
    primeVoice();
    if (listening) {
      recognitionRef.current?.stop?.();
      setListening(false);
      return;
    }
    try {
      const Recognition =
        (window as any).SpeechRecognition || (window as any).webkitSpeechRecognition;
      const recognition = new Recognition();
      recognition.lang = "en-US";
      recognition.interimResults = true;
      recognition.continuous = false;
      let finalText = "";
      recognition.onresult = (event: any) => {
        let interim = "";
        for (let i = event.resultIndex; i < event.results.length; i += 1) {
          const chunk = event.results[i][0].transcript;
          if (event.results[i].isFinal) finalText += chunk;
          else interim += chunk;
        }
        setInput(finalText + interim);
      };
      recognition.onend = () => {
        setListening(false);
        const spoken = finalText.trim();
        if (spoken) void sendRef.current(spoken);
      };
      recognition.onerror = () => setListening(false);
      recognitionRef.current = recognition;
      setListening(true);
      recognition.start();
    } catch {
      setListening(false);
    }
  }

  const mindLabel = useMemo(() => {
    if (!status) return "";
    return status.simulated
      ? "Simulated mind (mock provider). Add a live key in Railway for the real one"
      : `Live mind: ${status.provider} · ${status.model}`;
  }, [status]);

  return (
    <section className="flex min-h-[60vh] flex-col overflow-hidden rounded-2xl border border-amber-300/20 bg-[#090d12] shadow-2xl shadow-black/30">
      <div className="flex flex-wrap items-center justify-between gap-3 border-b border-white/10 bg-black/20 px-4 py-3 text-xs">
        <div className="flex items-center gap-2">
          <span className={`h-2.5 w-2.5 rounded-full ${authed ? "bg-emerald-400" : "bg-amber-400"}`} />
          <span className="font-mono text-white/60">devon</span>
          {mindLabel && (
            <span className="hidden rounded-full border border-white/10 bg-black/30 px-3 py-1 text-white/45 sm:inline">
              {mindLabel}
            </span>
          )}
        </div>
        <div className="flex items-center gap-2">
          <button
            type="button"
            onClick={() => {
              primeVoice();
              setVoiceOut((v) => !v);
            }}
            className={`rounded-full border px-3 py-1 transition ${
              voiceOut
                ? "border-amber-300/40 bg-amber-300/10 text-amber-200"
                : "border-white/10 bg-black/30 text-white/45"
            }`}
          >
            Voice {voiceOut ? "on" : "off"}
          </button>
          {authed && (
            <button
              type="button"
              onClick={() => clearSession()}
              className="rounded-md px-2 py-1 text-white/45 transition hover:bg-white/5 hover:text-white/80"
            >
              Sign out
            </button>
          )}
        </div>
      </div>

      <div className="max-h-[60vh] flex-1 space-y-3 overflow-y-auto px-4 py-5 sm:px-6">
        {messages.map((message) => (
          <div
            key={message.id}
            className={`max-w-[92%] sm:max-w-[80%] ${message.role === "you" ? "ml-auto" : ""}`}
          >
            <div
              className={`whitespace-pre-wrap break-words rounded-2xl px-4 py-3 text-sm leading-6 ${
                message.role === "you"
                  ? "bg-amber-300/15 text-amber-100"
                  : message.role === "devon"
                    ? "border border-white/10 bg-white/[0.04] text-white/85"
                    : "text-white/40"
              }`}
            >
              {message.text}
            </div>
            {message.chips && message.chips.length > 0 && (
              <div className="mt-1.5 flex flex-wrap gap-1.5">
                {message.chips.map((chip) => (
                  <span
                    key={chip}
                    className="rounded-full border border-white/10 bg-black/30 px-2 py-0.5 text-[10px] uppercase tracking-wide text-white/40"
                  >
                    {chip}
                  </span>
                ))}
              </div>
            )}
          </div>
        ))}
        {busy && <p className="text-xs text-white/35">DEVON is working…</p>}
        <div ref={endRef} />
      </div>

      {pending && (
        <Decision source="Voice or text · task approval">
        <div className="border-t border-sky-400/20 bg-sky-400/[0.06] px-4 py-4 sm:px-6">
          <p className="text-xs font-semibold uppercase tracking-[0.18em] text-sky-300">
            Your ruling required
          </p>
          <p className="mt-1 text-sm text-white">{pending.title}</p>
          <div className="mt-3 flex gap-2">
            <button
              type="button"
              disabled={busy}
              onClick={() => void decide("refuse")}
              className="min-h-11 flex-1 rounded-lg border border-white/15 px-4 text-sm font-medium text-white/70 transition hover:bg-white/5 disabled:opacity-40 sm:flex-none sm:px-6"
            >
              Refuse
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => void decide("approve")}
              className="min-h-11 flex-1 rounded-lg bg-sky-300 px-4 text-sm font-semibold text-[#071017] transition hover:bg-sky-200 disabled:opacity-40 sm:flex-none sm:px-6"
            >
              Approve and execute
            </button>
          </div>
        </div>
        </Decision>
      )}

      {confirming && (
        <Decision source="Voice or text · confirm action">
        <div className="border-t border-amber-400/25 bg-amber-400/[0.07] px-4 py-4 sm:px-6">
          <p className="text-xs font-semibold uppercase tracking-[0.18em] text-amber-300">
            This one cannot be walked back
          </p>
          <p className="mt-1 font-mono text-sm text-white">{confirming.tool}</p>
          {confirming.detail && (
            <p className="mt-1 text-sm text-white/70">{confirming.detail}</p>
          )}
          {Object.keys(confirming.args).length > 0 && (
            <pre className="mt-2 max-h-40 overflow-auto rounded-lg border border-white/10 bg-black/40 p-3 text-xs text-white/60">
              {JSON.stringify(confirming.args, null, 2)}
            </pre>
          )}
          <div className="mt-3 flex gap-2">
            <button
              type="button"
              disabled={busy}
              onClick={() => void confirmAction(false)}
              className="min-h-11 flex-1 rounded-lg border border-white/15 px-4 text-sm font-medium text-white/70 transition hover:bg-white/5 disabled:opacity-40 sm:flex-none sm:px-6"
            >
              Leave it
            </button>
            <button
              type="button"
              disabled={busy}
              onClick={() => void confirmAction(true)}
              className="min-h-11 flex-1 rounded-lg bg-amber-300 px-4 text-sm font-semibold text-[#171006] transition hover:bg-amber-200 disabled:opacity-40 sm:flex-none sm:px-6"
            >
              Yes, run it
            </button>
          </div>
        </div>
        </Decision>
      )}

      {turnId && (
        <div className="flex items-center justify-between gap-3 border-t border-white/10 bg-black/30 px-4 py-2 text-xs sm:px-6">
          <span className="font-mono text-white/40">working · {turnId}</span>
          <button
            type="button"
            onClick={() => void halt()}
            className="min-h-9 rounded-lg border border-rose-400/40 px-3 text-xs font-medium text-rose-200 transition hover:bg-rose-400/10"
          >
            Stop
          </button>
        </div>
      )}

      {!authed ? (
        <form
          onSubmit={recovering ? resetPassword : signIn}
          className="border-t border-white/10 bg-black/25 p-4 sm:p-5"
        >
          <p className="mb-3 text-xs text-white/45">
            {recovering
              ? "Set a new password with your recovery key. The key is the one in the deployment environment, not your password."
              : "Sign in to wake DEVON. First time with an email creates the account."}
          </p>
          <div className="grid gap-3 sm:grid-cols-[1fr_1fr_auto]">
            <input
              value={email}
              onChange={(event) => setEmail(event.target.value)}
              type="email"
              inputMode="email"
              autoComplete="email"
              placeholder="you@example.com"
              className="min-h-11 w-full rounded-lg border border-white/10 bg-black/30 px-3 text-sm text-white outline-none transition placeholder:text-white/25 focus:border-amber-300/40"
            />
            <input
              value={password}
              onChange={(event) => setPassword(event.target.value)}
              type="password"
              autoComplete={recovering ? "new-password" : "current-password"}
              placeholder={
                recovering ? "New password (8+ characters)" : "Password (8+ characters)"
              }
              className="min-h-11 w-full rounded-lg border border-white/10 bg-black/30 px-3 text-sm text-white outline-none transition placeholder:text-white/25 focus:border-amber-300/40"
            />
            <button
              type="submit"
              disabled={
                authBusy || !email || password.length < 8 || (recovering && !recoveryKey)
              }
              className="min-h-11 rounded-lg bg-amber-300 px-6 text-sm font-bold text-[#151006] transition hover:bg-amber-200 disabled:cursor-not-allowed disabled:opacity-30"
            >
              {authBusy
                ? recovering
                  ? "Resetting…"
                  : "Signing in…"
                : recovering
                  ? "Reset"
                  : "Sign in"}
            </button>
          </div>

          {!recovering && (
            <input
              value={inviteKey}
              onChange={(event) => setInviteKey(event.target.value)}
              type="password"
              autoComplete="off"
              spellCheck={false}
              placeholder="Invite key, only for the first sign-in on a deployment (DEVON_REGISTRATION_KEY)"
              className="mt-3 min-h-11 w-full rounded-lg border border-amber-300/25 bg-black/30 px-3 font-mono text-sm text-white outline-none transition placeholder:text-white/25 focus:border-amber-300/40"
            />
          )}

          {recovering && (
            <input
              value={recoveryKey}
              onChange={(event) => setRecoveryKey(event.target.value)}
              type="password"
              autoComplete="off"
              spellCheck={false}
              placeholder="Recovery key (DEVON_RECOVERY_KEY)"
              className="mt-3 min-h-11 w-full rounded-lg border border-amber-300/25 bg-black/30 px-3 font-mono text-sm text-white outline-none transition placeholder:text-white/25 focus:border-amber-300/40"
            />
          )}

          <button
            type="button"
            onClick={() => {
              setRecovering((was) => !was);
              setAuthError("");
              setRecoveryKey("");
            }}
            className="mt-3 text-xs text-white/40 underline-offset-2 transition hover:text-white/70 hover:underline"
          >
            {recovering ? "Back to sign in" : "Forgot your password?"}
          </button>

          {authError && <p className="mt-2 text-xs text-red-300">{authError}</p>}
        </form>
      ) : (
        <form
          onSubmit={(event) => {
            event.preventDefault();
            void send();
          }}
          className="border-t border-white/10 bg-black/25 p-4 sm:p-5"
        >
          <div className="mb-3 flex flex-wrap items-center gap-2 text-[11px]">
            {(["auto", "ask", "do", "keep"] as const).map((option) => (
              <button
                key={option}
                type="button"
                onClick={() => setMode(option)}
                className={`rounded-full border px-3 py-1 uppercase tracking-wide transition ${
                  mode === option
                    ? "border-amber-300/40 bg-amber-300/10 text-amber-200"
                    : "border-white/10 bg-black/30 text-white/40"
                }`}
              >
                {option === "auto" ? "Auto" : option === "ask" ? "Answer" : option === "do" ? "Execute" : "Keep"}
              </button>
            ))}
            <span className="text-white/30">
              Auto: questions get answers, directives get done.
            </span>
          </div>
          <div className="flex items-end gap-2">
            {voiceSupported && (
              <button
                type="button"
                onClick={toggleMic}
                aria-label={listening ? "Stop listening" : "Talk to DEVON"}
                className={`flex h-12 w-12 shrink-0 items-center justify-center rounded-full border text-lg transition ${
                  listening
                    ? "animate-pulse border-red-400/50 bg-red-400/15 text-red-300"
                    : "border-amber-300/30 bg-amber-300/10 text-amber-200 hover:bg-amber-300/20"
                }`}
              >
                {listening ? "■" : "🎙"}
              </button>
            )}
            <textarea
              value={input}
              onChange={(event) => setInput(event.target.value)}
              onKeyDown={(event) => {
                if (event.key === "Enter" && !event.shiftKey) {
                  event.preventDefault();
                  void send();
                }
              }}
              disabled={busy}
              rows={2}
              placeholder={listening ? "Listening…" : "Talk to DEVON, or type it"}
              className="min-h-12 flex-1 resize-none rounded-xl border border-white/10 bg-[#05080c] px-4 py-3 text-sm leading-6 text-white outline-none transition placeholder:text-white/25 focus:border-amber-300/35 disabled:opacity-50"
            />
            <button
              type="submit"
              disabled={busy || !!pending || !!confirming || !input.trim()}
              className="min-h-12 rounded-lg bg-amber-300 px-5 text-xs font-bold text-[#151006] transition hover:bg-amber-200 disabled:cursor-not-allowed disabled:opacity-30"
            >
              SEND
            </button>
          </div>
        </form>
      )}
    </section>
  );
}
