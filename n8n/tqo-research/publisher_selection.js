const requests=$('Free source batches').all(),urls=new Map();
const safe=['www.army.mil','www.armyupress.army.mil','www.nist.gov','www.bls.gov','www.census.gov','learn.microsoft.com','developers.google.com','ffmpeg.org','www.ffmpeg.org'];
for(const item of $input.all()){
 const j=item.pairedItem?.item;
 if(!Number.isInteger(j)||!requests[j])throw Error('Missing query link');
 const r=requests[j].json;
 const list=Array.isArray(item.json.results)?item.json.results:[];
 for(const p of list){
  const u=String(p.url||'').split(/[?#]/)[0];
  const m=/^https:\/\/([a-z0-9.]+)(\/[a-zA-Z0-9_./~-]+)$/.exec(u);
  if(!m||!safe.includes(m[1])||!(m[1]===r.host||m[1].endsWith('.'+r.host))||/\/answers\/|\.\.|[.](pdf|docx?|zip|exe|xml|pptx?|xlsx?|mp4|png|jpg)$/i.test(u))continue;
  if(!urls.has(u))urls.set(u,{url:u,origin:m[1],assignments:[]});
  urls.get(u).assignments.push(r);break;
 }
}
return [...urls.values()].map(json=>({json}));