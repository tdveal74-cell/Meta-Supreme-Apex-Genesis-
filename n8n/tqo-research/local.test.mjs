import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {createRequire} from "node:module";
const req=createRequire(import.meta.url);
const graph=dir=>JSON.parse(readFileSync(new URL("../"+dir+"/workflow.json",import.meta.url)));
const r=graph("tqo-research"),o=graph("os29");
function code(w,k){return new Function("$input","$","require","$json",w.nodes.find(n=>n.name===k).parameters.jsCode)}
for(const w of [r,o]){
 const todo=w.nodes.filter(n=>n.type.endsWith("Trigger")).map(n=>n.name),seen=new Set();
 while(todo.length){
  const k=todo.pop();if(seen.has(k))continue;seen.add(k);
  const n=w.nodes.find(t=>t.name===k);
  assert(!n.disabled&&!/airtable|firecrawl|emailSend/i.test(n.type));
  if(n.type.endsWith('httpRequest'))assert(['Free publisher HTTP','Topic discovery','Local source critic','Fetch Policy Page'].includes(k));
  for(const e of (w.connections[k]?.main||[]).flat())todo.push(e.node);
 }
 assert(!seen.has('Write Research to Row'));
 assert(seen.has(w===r?'Local Script Doctor':'Policy evidence'));
}
const row={show:"TQO",tableRef:"2GtmrFcTNqVMbddh",id:99,topic:"Employment statistics"};
const query={terms:"employment statistics",host:"bls.gov",query:"employment statistics site:bls.gov",rows:[row]};
const s={origin:"www.bls.gov",url:"https://www.bls.gov/example",assignments:[query]};
const body="<html><body>"+"The employment statistics report is published by the Bureau of Labor Statistics. ".repeat(15)+"</body></html>";
const page={json:{body,statusCode:200},pairedItem:{item:0}};
const refs={"Publisher selection":[{json:s}],"Free source batches":[{json:query}],"Free publisher HTTP":[page]};
const node=k=>({all:()=>refs[k]});
const candidate=code(r,"Evidence only - approval required")({all:()=>[page]},node,req)[0].json;
function verdict(changes={},content="APPROVE"){
 refs["Local evidence checks"]=code(r,"Local evidence checks")({all:()=>[{json:{...candidate,...changes}}]},node,req);
 const result=code(r,"Local Script Doctor")({all:()=>[{pairedItem:{item:0},json:{choices:[{finish_reason:"stop",message:{content}}]}}]},node,req)[0].json;
 assert.equal(result.release,false);assert.equal(result.approved,false);return result.doctorVerdict;
}
assert.equal(verdict(),"APPROVE");
for(const change of [{digest:"0".repeat(64)},{id:1},{query:"employment statistics site:fake.org"},{reviewText:"altered"},{truncated:true},{origin:"fake.org"}])assert.equal(verdict(change),"REJECT");
for(const msg of ["","REJECT","APPROVE REJECT"])assert.equal(verdict({},msg),"REJECT");
const prep=code(o,"Validate native watch list"),spec=JSON.parse(o.nodes.find(n=>n.name==="Validate native watch list").parameters.jsCode.split("\n")[0].split("=")[1].slice(0,-1));
const list=Object.entries(spec).map(([id,url])=>({json:{id:Number(id),url,watch:true}}));
assert.throws(()=>prep({all:()=>list.slice(0,8).concat({json:{...list[0].json,id:"1"}})}));
for(const entry of prep({all:()=>list})){
 const y=code(o,"Fingerprint & Compare")(null,()=>({first:()=>entry}),req,{statusCode:200,body:"<html>Garden text</html>".repeat(300)});
 assert.equal(y[0].json.failed,true);
}
console.log("Local doctor, isolation, identity and nine unrelated-page tests passed");
