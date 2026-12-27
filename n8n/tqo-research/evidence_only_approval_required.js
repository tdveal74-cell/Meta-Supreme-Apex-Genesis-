function plainText(html){
 if(html.length>2000000||!/<html(?:\s[^<>]*)?>/i.test(html)||!/<\/html>/i.test(html))return '';
 const startTag=/<html(?:\s[^<>]*)?>/i.exec(html);
 const endTag=html.search(/<\/html>/i);
 if(endTag<=startTag.index||/\/>$/.test(startTag[0]))return '';
 if(/<(?:script|style|nav|footer|svg)\b/i.test(html.slice(0,startTag.index)))return '';
 html=html.slice(startTag.index+startTag[0].length,endTag);
 const out=[],stack=[];
 const tags=/<(\/?)([a-z][a-z0-9]*)\b[^<>]*>|<[^<>]*>/gi;
 let start=0,t;
 while((t=tags.exec(html))){
  if(!stack.length)out.push(html.slice(start,t.index));
  const tag=(t[2]||'').toLowerCase();
  if(['script','style','svg','footer','nav'].includes(tag)){
   if(t[1]){if(stack.at(-1)===tag)stack.pop();}
   else if(/\/>$/.test(t[0])){if(tag!=='svg')return '';}
   else stack.push(tag);
  }
  start=tags.lastIndex;
 }
 if(stack.length)return '';
 out.push(html.slice(start));
 return out.join(' ').replace(/\s+/g,' ').trim();
}
const crypto=require('crypto'),ref=$('Publisher selection').all(),results=[];
for(const item of $input.all()){
 const j=item.pairedItem?.item;
 if(!Number.isInteger(j)||!ref[j]) throw Error('Missing publisher identity');
 const s=ref[j].json,v=item.json,body=String(v.body||v.data||'');
 const clean=plainText(body);
 const ok=!v.error&&v.statusCode===200&&/<\/html>/i.test(body)&&clean.length>=850&&!/captcha challenge|access denied|verify you are human/i.test(clean.slice(0,400));
 for(const a of s.assignments){
 const words=a.terms.split(' ').filter(w=>w.length>=3);
 const hits=words.filter(w=>clean.toLowerCase().includes(w.toLowerCase()));
 const valid=ok&&hits.length>=Math.min(2,words.length);
 for(const r of a.rows)results.push({json:{...r,url:s.url,origin:s.origin,query:a.query,hits,retrievedUTC:new Date().toISOString(),sourceState:valid?'CANDIDATE_ONLY':'UNVERIFIED',approved:false,release:false,digest:ok?crypto.createHash('sha256').update(body).digest('hex'):null,reviewText:ok?clean.slice(0,45000):'',truncated:clean.length>45000,review:'Check exact passage, publisher, scope, named origin and date. Require Script Doctor and owner review. No production write.'}});
 }}
return results;