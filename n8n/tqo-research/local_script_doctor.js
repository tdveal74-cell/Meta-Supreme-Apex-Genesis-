const ref=$('Local evidence checks').all(),seen=new Set();
return $input.all().map(({json:reply,pairedItem},i)=>{
 const j=pairedItem?.item;
 if(!Number.isInteger(j)||!ref[j])throw Error('Unlinked doctor result');
 const {body,reviewText,...r}=ref[j].json;
 const reasons=[...r.reasons];
 const raw=String(reply.choices?.[0]?.message?.content||'').trim();
 if(reply.error||reply.choices?.length!==1||reply.choices[0].finish_reason!=='stop'||!/^APPROVE\.?$/.test(raw))reasons.push('local critic did not approve');
 if(!r.quote||!reviewText.includes(r.quote)||r.claim!==r.quote||seen.has(r.key))reasons.push('invalid or duplicate evidence');
 seen.add(r.key);
 return {json:{...r,reasons,doctorVerdict:reasons.length?'REJECT':'APPROVE',criticResponse:raw.slice(0,40),approved:false,release:false,ownerReviewRequired:true},pairedItem:{item:i}};
});