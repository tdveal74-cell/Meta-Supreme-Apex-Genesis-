"""Offline private review. Never writes to V5, grants clearance or calls providers."""
import re
import unicodedata
from difflib import SequenceMatcher
from pathlib import Path


def key(value):
    return ' '.join(re.findall(r'[^_\W]+', unicodedata.normalize('NFKC',value).casefold()))

def overlaps(a,b):
    x,y = key(a),key(b)
    return x == y or SequenceMatcher(None,x,y,autojunk=False).ratio() >= .89

def options():
    text=(Path(__file__).resolve().parents[2]/'services/agents/viewer_questions.txt').read_text()
    entries=re.findall(r'\bTL(\d+) ([^|.]+)',text.split('make calls. ')[-1])
    if [int(i) for i,_ in entries]!=list(range(1,101)):
        raise ValueError('Check title library')
    return {int(i):v.strip() for i,v in entries}

def canonical(value):
    if not isinstance(value,str):
        return ''
    k=key(value).replace(' ','')
    return {'tqo':'TQO','thequietoperator':'TQO','nco':'NCO Forge','ncoforge':'NCO Forge',
            'tsws':'TSWS','theshadowweshare':'TSWS','acx':'ACX','ascensioncaudex':'ACX'}.get(k,k)

def review(item,history,metrics=()):
    """history combines current batch and prior titles. Evidence requires owner review."""
    def hold(reason):
        return dict(status='hold',reason=reason)
    req=('content_id','revision','brand','title','opening','payoff','image','promise','owner')
    if any(not isinstance(item.get(k),str) or not key(item[k]) for k in req):
        return hold('missing evidence')
    if item.get('editable') is not True or item.get('aa1_checked') is not True:
        return hold('locked or unchecked')
    brand=canonical(item['brand'])
    gate={'TQO':'practical_choice','NCO Forge':'instructor_checked','NCO':'instructor_checked',
          'TSWS':'canon_checked','ACX':'lore_checked'}.get(brand,'registered_owner_checked')
    if item.get(gate) is not True:
        return hold(gate)
    if brand=='TSWS' and (item['owner']!='@tsws-director' or item.get('promo_only') is not True):
        return hold('director promo only')
    if brand in ('NCO','NCO Forge') and item.get('basis') not in ('documented','labeled simulation'):
        return hold('training basis')
    n=item.get('format')
    if not isinstance(n,int) or isinstance(n,bool) or n not in options():
        return hold('unknown format')
    if history is None or item.get('history_checked') is not True:
        return hold('unverified history')
    family=next((s for s in ({14,22},{42,43},{55,61},{90,94}) if n in s),{n})
    for old in history:
        if not isinstance(old,dict) or any(not isinstance(old.get(k),str) or not key(old[k])
                                           for k in ('title','promise')):
            return hold('incomplete history')
        if 'same_batch' in old and not isinstance(old['same_batch'],bool):
            return hold('invalid batch')
        if old.get('same_batch') and (not isinstance(old.get('format'),int) or isinstance(old.get('format'),bool) or not 1<=old['format']<=100):
            return hold('invalid format')
        if (old.get('content_id'),old.get('revision'))==(item['content_id'],item['revision']):
            return hold('reuse existing review')
        if overlaps(item['title'],old['title']) or overlaps(item['promise'],old['promise']):
            return hold('title or promise collision')
        if old.get('format') in family and old.get('same_batch') is True:
            return hold('related angle in batch')
    keys=('content_id','revision','title','window')
    hits=[m for m in metrics if isinstance(m,dict) and canonical(m.get('brand'))==brand
          and all(isinstance(item.get(k),str) and key(item[k]) and m.get(k)==item[k] for k in keys)]
    result=dict(status='private owner review',format=n,v5='unverified')
    if len(hits)==1:
        result['v5']={k:hits[0][k] for k in ('impressions','ctr','retention','attributed_revenue')
                      if hits[0].get(k) is not None} or 'unverified'
    return result
