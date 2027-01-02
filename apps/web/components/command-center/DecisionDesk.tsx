"use client";

import { createContext, useContext, type ReactNode } from "react";
import { createPortal } from "react-dom";

// Only the display location is shared. Each origin keeps its own capability.
export const DecisionDesk = createContext<HTMLElement | null>(null);
export function Decision({ source, children }: { source: string; children: ReactNode }) {
  const outlet = useContext(DecisionDesk);
  if (!outlet) return <>{children}</>;
  return createPortal(
    <article className="border-l-4 border-amber-300 bg-[#192129] p-3">
      <h3 className="mb-2 font-semibold text-amber-200">{source}</h3>
      {children}
    </article>, outlet
  );
}
