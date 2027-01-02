"use client";

import {useEffect, useState} from "react";
import {API_BASE} from "@/lib/api-base";

type Row = Record<string, unknown>;
const valid = (x:unknown):x is Row => !!x && typeof x==="object" && !Array.isArray(x);
const label = (x:unknown) => typeof x==="string" ? x.trim() : "";
function session(){
  return localStorage.getItem("devon-chat-token") || sessionStorage.getItem("devon-chat-token");
}

async function read(path:string, signal:AbortSignal) {
  const token=session();
  if (!token) throw Error();
  const response=await fetch(API_BASE+path,{signal,cache:"no-store",redirect:"error",
    headers:{Authorization:"Bearer "+token}});
  if (!response.ok) throw Error();
  const data:unknown=await response.json();
  if (session()!==token || !Array.isArray(data) || !data.every(valid)) throw Error();
  return data as Row[];
}

function unique(rows:Row[], key:string) {
  const records=new Map<string,Row>();
  for (const row of rows) {
    const id=label(row[key]);
    if(!id || id!==row[key] || !label(row.state)) throw Error();
    if(!records.has(id)) records.set(id,row);
  }
  return records;
}

function Evidence({id}:{id:string}){
  const [result,setResult]=useState("Checking receipts…");
  useEffect(()=>{
    const controller=new AbortController();
    const {signal}=controller;
    async function check(){
      if(!/^[a-zA-Z0-9_-]+$/.test(id)) throw Error();
      const rows=await read("/agent-tasks/"+encodeURIComponent(id)+"/verification-receipts",signal);
      const latest=rows[0];
      if(signal.aborted) return;
      if(!latest) return setResult("No receipt found.");
      const t=latest.trace;
      if(latest.task_id!==id || !valid(t) || t.task_id!==id || !label(latest.id)) throw Error();
      const {required,unresolved}=t;
      if(typeof required!=="number" || typeof unresolved!=="number" ||
        !Number.isSafeInteger(required) || !Number.isSafeInteger(unresolved) ||
        unresolved<0 || required<unresolved) throw Error();
      const route=label(t.route_version);
      const scope=(!route || route.includes("unrecorded"))?"Version unknown":("Route "+route);
      const score=required ? (required-unresolved)+" of "+required+" checks passed" : "No checks declared";
      setResult([scope,score,label(t.stop_reason),label(latest.id)].filter(Boolean).join(" · "));
    }
    check().catch(()=>{if(!signal.aborted) setResult("Receipt unavailable. Outcome unverified.")});
    return ()=>controller.abort();
  },[id]);
  return <p role="status" className="break-all py-2 text-sm text-amber-200">{result}</p>;
}

export function LearningReview(){
  const [tasks,setTasks]=useState<Map<string,Row>|null>();
  const [skills,setSkills]=useState<Map<string,Row>|null>();
  const [selected,select]=useState("");
  useEffect(()=>{
    const c=new AbortController();
    const {signal}=c;
    read("/agent-tasks?limit=100&offset=0",signal).then(rows=>unique(rows,"task_id"))
      .then(data=>{if(!signal.aborted)setTasks(data)}).catch(()=>{if(!signal.aborted)setTasks(null)});
    read("/agent-expansion/skill-proposals",signal).then(rows=>unique(rows,"proposal_id"))
      .then(data=>{if(!signal.aborted)setSkills(data)}).catch(()=>{if(!signal.aborted)setSkills(null)});
    return ()=>c.abort();
  },[]);
  const groups=new Map<string,string[]>();
  for(const [id,row] of tasks??[]){
    const reason=label(row.failure_reason);
    if(row.state==="failed" && reason) groups.set(reason,[...(groups.get(reason)??[]),id]);
  }
  const repeats=[...groups.values()].filter(ids=>ids.length>=2).sort((a,b)=>b.length-a.length);
  function inspect(id:string){
    return <div key={id}><button className="break-all py-1 text-left underline" aria-expanded={selected===id}
      onClick={()=>select(selected===id?"":id)}>Inspect {id}</button>
      {selected===id && <Evidence id={id}/>}</div>;
  }
  return <section aria-label="Learning review" className="space-y-4 rounded-xl border border-white/15 p-5">
    <h2 className="text-xl font-semibold">What failed more than once?</h2>
    <p className="text-sm text-white/70">Matching failure messages across distinct tasks. Compare the recorded versions before drawing conclusions.</p>
    {tasks===undefined?"Reading tasks…":tasks===null?"Task history unavailable.":<>
      <p>{tasks.size} recent tasks · {repeats.length} repeated failure groups</p>
      {repeats.map(ids=><div key={ids[0]} className="border-t border-white/15 pt-3">
        <h3>{ids.length} tasks reported the same error</h3>{ids.map(inspect)}
      </div>)}
    </>}
    <h2 className="border-t border-white/15 pt-4 text-xl font-semibold">Skill proposals</h2>
    <p className="text-sm text-white/70">Each proposal links to its original task. A measured improvement requires comparable tests before and after a change.</p>
    {skills===undefined?"Reading proposals…":skills===null?"Proposal history unavailable.":!skills.size?"No proposals returned.":
      [...skills].map(([id,s])=><div className="break-words" key={id}>
        <h3>{label(s.name)||"Unnamed skill"} · {label(s.state)}</h3>
        {label(s.source_task_id)?inspect(label(s.source_task_id)):"Source unknown"}
      </div>)}
  </section>;
}
