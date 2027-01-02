"use client";

import Link from "next/link";
import { useSearchParams } from "next/navigation";
import { useCallback, useEffect, useState, type ReactNode } from "react";
import { DevonChat } from "../devon/DevonChat";
import { DecisionDesk } from "./DecisionDesk";
import { LearningReview } from "./LearningReview";

const views = [["agents","Tasks & receipts"],["learning","Learning"],["control","Estate"],["command","System & access"]] as const;
export function DevonWorkspace({ command, control, agents }: {
  command: ReactNode; control: ReactNode; agents: ReactNode;
}) {
  const query = useSearchParams();
  const requested = query.get("view");
  const view = views.find(([key]) => key === requested)?.[0] ?? "agents";
  const [outlet, setOutlet] = useState<HTMLDivElement|null>(null);
  const [session, setSession] = useState(0);
  const [signedIn, setSignedIn] = useState(false);
  const [panelSession, setPanelSession] = useState(0);
  const refreshPanels = useCallback(() => setPanelSession(value => value + 1), []);
  const expire = useCallback(() => { setSignedIn(false); setSession(value => value + 1); }, []);
  const reset = useCallback(() => {
    refreshPanels();
    setSession(value => value + 1);
    setSignedIn(false);
  }, [refreshPanels]);
  useEffect(() => {
    function changed(e: StorageEvent) {
      if (!e.key || e.key === "devon-chat-token") reset();
    }
    window.addEventListener("storage", changed);
    return () => window.removeEventListener("storage", changed);
  }, [reset]);
  return (
    <DecisionDesk.Provider value={outlet}>
      <div className="min-h-screen bg-[#091015] px-3 pb-10 text-[#ecf0ef] sm:px-6">
        <header className="mx-auto flex max-w-[1560px] flex-wrap items-center justify-between gap-3 border-b border-white/15 py-4">
          <h1 className="text-lg font-semibold tracking-widest text-amber-200">DEVON <span className="ml-2 text-sm font-normal tracking-normal text-white/70">Command Center</span></h1>
          <nav aria-label="DEVON workspace" className="flex flex-wrap gap-2 text-sm">
            {views.map(([key,label]) => <Link key={key} scroll={false} prefetch={false}
              href={"/command-center?view="+key} aria-current={view===key?"page":undefined}
              className={view===key?"border-b-2 border-amber-300 p-2 text-amber-200":"p-2 text-white/75"}>{label}</Link>)}
            <Link href="/knowledge/import" target="_blank" rel="noopener" className="p-2">Notebook import ↗</Link>
          </nav>
        </header>
        <section aria-label="Decisions waiting for you" className="mx-auto max-w-[1560px]">
          <div ref={setOutlet} aria-live="polite" className="grid gap-3 py-4 empty:hidden lg:grid-cols-2" />
        </section>
        <div className="mx-auto grid max-w-[1560px] gap-5 pt-4 xl:grid-cols-[minmax(360px,0.9fr)_minmax(0,1.3fr)]">
          <div id="conversation" className="min-w-0">
            <DevonChat key={session} onSession={setSignedIn} onSignedOut={reset} onExpired={expire} onSignedIn={refreshPanels}/>
          </div>
          <div key={panelSession} className="min-w-0">
            {signedIn && <div hidden={view!=="agents"}>{agents}</div>}
            {!signedIn && view==="agents" && <p className="p-6 text-white/75">Sign in to review recent tasks and decisions.</p>}
            {view==="learning" && (signedIn ? <LearningReview key={session}/> : <p>Sign in to review task evidence.</p>)}
            {view==="control" && control}
            {view==="command" && command}
          </div>
        </div>
      </div>
    </DecisionDesk.Provider>
  );
}
