from title_review import options, review

assert len(set(options().values()))==100
item=dict(content_id='sample',revision='r',brand='TQO',title='A check before signing',
          opening='first beat',payoff='second beat',promise='verify entries',image='receipt',
          owner='fixture',editable=True,aa1_checked=True,practical_choice=True,format=14,
          history_checked=True,window='week')
def check(x,h=(),m=()):
    return review({**item,**x},h,m)
for i in range(1,101):
    assert check(dict(format=i))['status']=='private owner review'
for brand,gate in [('NCO Forge','instructor_checked'),('TSWS','canon_checked'),
                   ('ACX','lore_checked'),('other','registered_owner_checked')]:
    b=dict(brand=brand)
    assert check(b)['status']=='hold'
    b.update({gate:True},basis='labeled simulation',owner='@tsws-director',promo_only=True)
    assert check(b)['status']=='private owner review'
for change in [dict(format=True),dict(format=0),dict(format=101),dict(editable=False),dict(aa1_checked=False),
               dict(payoff=''),dict(history_checked=False),dict(brand='TSWS',canon_checked=True),
               dict(brand='NCO',instructor_checked=True)]:
    assert check(change)['status']=='hold'
for old in [item,dict(title='A CHECK before signing!',promise='other'),
            dict(title='Another',promise='verify entries'),dict(title='Another',promise='other',format=22,same_batch=True)]:
    assert check({},[old])['status']=='hold'
m={**item,'ctr':0,'attributed_revenue':1,'other':'omit'}
assert check({},[],[m])['v5']==dict(ctr=0,attributed_revenue=1)
for records in [[],[m,m],[{**m,'window':'other'}],[{**m,'revision':'old'}],[{**m,'title':'other'}]]:
    assert check({},[],records)['v5']=='unverified'
print('PASS 100 options, brand holds, repeat checks and metric isolation')
for alias in ['tsws','The Shadow We Share','TSWS ', 'T.S.W.S.']:
    assert check(dict(brand=alias,registered_owner_checked=True))['status']=='hold'
assert check({},[],[{**m,'brand':'ACX'}])['v5']=='unverified'
assert check({},[],[{**m,'brand':None}])['v5']=='unverified'
for bad in [dict(promise='  ',format=22),dict(promise='other',format='22'),dict(promise='other',format=22)]:
    assert check({},[dict(title='Another',same_batch=True,**bad)])['status']=='hold'
print('PASS independent regression cases')
