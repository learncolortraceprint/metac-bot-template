import json,re,sys
R='/tmp/claude-0/s/723286500071/scratchpad/raw/'
AG='agent_marketplaces'; TODAY='2026-12-15'
out=[]
def add(r):
    r.setdefault('collected_by',AG); out.append({k:v for k,v in r.items() if v is not None})
def num(s): return int(s.replace(',','')) if s else None

# ---------------- Empire Flippers ----------------
ef=json.load(open(R+'ef_parsed.json'))
# listings seen inline (not saved to file) - transcribed from scrape output
inline=[
 dict(id='89701',niche='SEO',mon='SaaS',price='1,611,971',profit='555,850',revenue='734,674',multiple='2.9x',first='2023',desc='This SaaS business provides an AI-powered SEO tool that helps marketers and business owners improve',trends=[('Profit','12','-1'),('Revenue','12','-11'),('Traffic','12','0')],src='https://empireflippers.com/marketplace/saas-businesses-for-sale/'),
 dict(id='88253',niche='News & Education, Travel',mon='SaaS',price='234,953',profit='71,198',revenue='73,483',multiple='3.3x',first='2018',desc='This Duolingo-style language learning platform, established in early 2018, specializes in an underserved language',trends=[('Profit','12','5'),('Revenue','12','5'),('Traffic','7','-3')],src='https://empireflippers.com/marketplace/saas-businesses-for-sale/'),
 dict(id='96756',niche='Business, Advertising, Digital Media',mon='SaaS',price='108,508',profit='38,753',revenue='58,016',multiple='2.8x',first='2018',desc='Launched in 2018, this business operates as a subscription-based SaaS platform providing marketing tools',trends=[('Profit','12','-37'),('Revenue','12','-28'),('Traffic','12','766')],src='https://empireflippers.com/marketplace/saas-businesses-for-sale/'),
 dict(id='97635',niche='Culinary',mon='Application',price='241,871',profit='86,382',revenue='649,408',multiple='2.8x',first='2021',desc='This listing is for an Application business established in June 2021, operating in the Culinary niche',trends=[('Profit','12','81'),('Revenue','12','94'),('Traffic','7','20')],src='https://empireflippers.com/marketplace/application-businesses-for-sale/'),
]
seen={}
for r in ef+inline:
    if r['id'] not in seen: seen[r['id']]=r
def ef_model(mon,niche,desc):
    m=mon.lower(); d=(desc or '').lower()
    if 'saas' in m: return 'micro_saas'
    if 'application' in m: return 'mobile_app'
    if 'amazon kdp' in m: return 'amazon_kdp'
    if m.startswith('amazon merch'): return 'print_on_demand'
    if m.startswith('youtube'): return 'faceless_youtube'
    if m.startswith('info product') or m.startswith('digital product'): return 'digital_product'
    if m.startswith('newsletter'): return 'paid_newsletter'
    if m.startswith('agency') or m.startswith('service'): return 'productized_service'
    if 'ecommerce' in m or 'amazon fba' in m or 'amazon fbm' in m or 'dropshipping' in m: return 'ecommerce'
    if 'subscription' in m and 'display' in m: return 'membership'
    if 'affiliate' in m or 'display' in m or 'associates' in m: return 'affiliate_site'
    return 'emerging'
PLAT={'micro_saas':'Stripe/payment processor; SEO','mobile_app':'Apple App Store / Google Play (store fees, ranking)','amazon_kdp':'Amazon KDP (single-platform; account/royalty policy risk)','print_on_demand':'Amazon Merch on Demand + KDP','faceless_youtube':'YouTube AdSense/Partner Program (demonetisation & algorithm risk)','digital_product':'own site + payment processor','paid_newsletter':'email platform; sponsors','productized_service':'client concentration','ecommerce':'Amazon / Shopify + suppliers; ad platforms','affiliate_site':'Google organic search + affiliate programs (Amazon Associates)','membership':'own platform'}
EF_HALAL0={'98510':'adult lifestyle jewelry niche (adult products)','96058':'tobacco accessories niche','97973':'romance & erotica KDP catalogue (adult content)'}
EF_REVIEW={'98699':'financial-markets education/subscription: check it is not trading signals','97415':'finance-adjacent content: check for interest/credit offers'}
for lid,r in seen.items():
    price=num(r['price']); prof=num(r['profit']); rev=num(r['revenue'])
    model=ef_model(r['mon'],r['niche'],r['desc'])
    tr='; '.join(f"{k} {p}% over {n} mo" for k,n,p in r['trends'])
    margin=round(100*prof/rev) if rev else None
    notes=(f"Empire Flippers listing #{lid}. Card figures are trailing-12-month: net profit ${prof:,}/yr, revenue ${rev:,}/yr (monthly = /12). "
           f"Net margin {margin}%. Asking ${price:,} = {r['multiple']} annual net profit. First made money {r['first']}. Monetisation tags: {r['mon']}. Card trends: {tr}. "
           "EF vets every listing (ownership, revenue & profit verified against the business, paid-traffic check) before it goes live; owner hours/week and name/URL are hidden until a verified buyer unlocks the listing.")
    rec=dict(name=f"Empire Flippers #{lid} ({r['niche'].split(',')[0]} {r['mon'].split(',')[0]})",url=f"https://empireflippers.com/listing/{lid}/",model_id=model,
        niche=r['niche'],problem_solved=(r['desc'] or '')+'...',monthly_revenue_usd=round(rev/12),monthly_profit_usd=round(prof/12),
        revenue_period='TTM average (EF listing card, Dec 2026)',revenue_evidence='broker_listed',profit_evidence='broker_listed',
        platform_dependency=PLAT.get(model),asking_price_usd=price,status='for_sale',source_url=r['src'],source_date=TODAY,confidence='high',notes=notes,halal_ok=1)
    if lid in EF_HALAL0: rec['halal_ok']=0; rec['notes']+=f" HALAL EXCLUDED: {EF_HALAL0[lid]}; not researched further."
    if lid in EF_REVIEW: rec['notes']+=f" Halal review needed: {EF_REVIEW[lid]}."
    if model=='mobile_app' and 'Subscription' in r['mon']: rec['product_pricing']='subscription'
    add(rec)

# ---------------- Flippa ----------------
HOURS={'14504089':(12,'10-14 hrs/wk'),'14675914':(0.6,'5 minutes a day'),'11439265':(0,'100% passive, no active work required (seller claim)'),
 '12989246':(1.5,'1-2 hours/week'),'14720859':(7,'~7 hrs/wk'),'14387997':(5,'VA-run, 5 hrs/wk'),'12206758':(7,'<1 hr/day'),'14902181':(5,'5 hrs/week'),
 '14906637':(5,'under 5 founder hours a week'),'14144546':(15,'10-20 hrs/wk'),'12259069':(0,'runs on ZERO hours per week (seller claim)'),
 '14748885':(7,'7 hrs/week'),'13436534':(14,'~2 hrs/day'),'11954986':(5,'only requires 5 hours a week from the founder'),'14273497':(2,'2 hrs/week')}
HALAL0={'11901406':'vape products','12211940':'automated trading software','14489587':'trading robots + trading signals',
 '12581158':'MT4 trading expert advisors + broker CPA','12769422':'trading bot software','11845659':'casino/betting affiliate','13438355':'BNPL / interest-based fintech bundle','14407429':'lottery software',
 '14720859':'sports betting content','12989246':'trading signals subscription','14718874':'astrology portfolio (fortune-telling)','14229649':'psychic reading business (fortune-telling)',
 '14572880':'gambling/slots Instagram','14000186':'likely adult content (premium studio content for male audience)','12959607':'sexuality content (adult-adjacent; review)'}
REVIEW={'11734387':'fintech for funding brokers: likely merchant-cash-advance/credit brokering (interest-based) - review','12166327':'homework-help marketplace: academic-integrity / deceptive-use risk','11816135':'online dating sites - review'}
def fl_model(typ,ind,title):
    t=(title or '').lower()
    if typ=='SaaS':
        if 'shopify' in t and 'app' in t: return 'shopify_app'
        if 'directory' in t or 'load board' in t or 'job board' in t: return 'niche_directory'
        if 'app' in t and ('ios' in t or 'android' in t or 'mobile' in t) and 'saas' not in t: return 'mobile_app'
        return 'micro_saas'
    if typ=='Content':
        if 'directory' in t: return 'niche_directory'
        if 'calculator' in t: return 'pro_calculator'
        if 'membership' in t or 'subscription' in t: return 'membership'
        if 'programmatic' in t: return 'programmatic_seo'
        return 'affiliate_site'
    if typ=='Ecommerce':
        if 'pod' in t or 'print' in t: return 'print_on_demand'
        return 'ecommerce'
    if typ in ('Service','Marketing Agency'): return 'productized_service'
    return 'emerging'
def fl_add(r,src,plat):
    fid=r['url'].split('/')[3].split('-')[0]
    if not r['profit'] and not r['rev']: return
    model=fl_model(r['type'],r['industry'],r['title'])
    t=(r['title'] or '').replace('\\|','|')
    margin=round(100*r['profit']/r['rev']) if r['rev'] and r['profit'] is not None else None
    notes=(f"Flippa listing {fid} ({r['cat']}). Avg monthly revenue ${r['rev']:,}, monthly profit ${r['profit'] if r['profit'] is not None else 'n/a'}"
           + (f", net margin {margin}%" if margin is not None else '') + (f"; profit multiple {r['mult']}x annual profit" if r['mult'] else '')
           + f"; listing age {r['age']}. " + ("Flippa 'Data Verified' badge (financials connected/verified by Flippa). " if r['verified'] else "Seller-supplied figures, no 'Data Verified' badge. ")
           + f"Listing title: {t[:220]}")
    rec=dict(name=f"Flippa {fid}: {t[:80]}",url=r['url'],model_id=model,niche=r['industry'],problem_solved=t[:200],
        monthly_revenue_usd=r['rev'],monthly_profit_usd=r['profit'],revenue_period='monthly average per Flippa listing card (Dec 2026)',
        revenue_evidence='broker_listed',profit_evidence='broker_listed' if r['profit'] is not None else None,
        platform_dependency=plat(model,t),asking_price_usd=r['ask'],status='for_sale',source_url=src,source_date=TODAY,
        confidence='medium' if r['verified'] else 'low',notes=notes,halal_ok=1)
    if fid in HOURS: rec['owner_hours_week']=HOURS[fid][0]; rec['maintenance_workload']=f"Seller-stated: {HOURS[fid][1]}"
    if fid in HALAL0: rec['halal_ok']=0; rec['notes']+=f" HALAL EXCLUDED: {HALAL0[fid]}; not researched further."
    if fid in REVIEW: rec['notes']+=f" Halal/ethics review needed: {REVIEW[fid]}."
    add(rec)
def plat(model,t):
    t=t.lower()
    if 'amazon' in t or 'fba' in t: return 'Amazon marketplace'
    if 'shopify' in t: return 'Shopify'
    if 'meta' in t or 'facebook' in t or 'tiktok' in t or 'instagram' in t: return 'Meta/TikTok social platforms'
    if model in ('affiliate_site','niche_directory','pro_calculator','programmatic_seo'): return 'Google organic search; display ad networks (Ezoic/Raptive/Mediavine) and affiliate programs'
    if model=='micro_saas': return 'payment processor; SEO'
    return None
done=set()
def ids(f): return [ (r,r['url'].split('/')[3].split('-')[0]) for r in json.load(open(R+f))]
# content: all with profit>=250/mo
for r,fid in ids('fl_content_parsed.json'):
    if fid in done: continue
    if (r['profit'] or 0)>=2000 or fid in HOURS or fid in HALAL0: fl_add(r,'https://flippa.com/buy/content-sites',plat); done.add(fid)
for r,fid in ids('fl_saas_parsed.json'):
    if fid in done: continue
    if (r['profit'] or 0)>=5000 or fid in HOURS or fid in HALAL0 or fid in REVIEW: fl_add(r,'https://flippa.com/buy/saas',plat); done.add(fid)
srch='https://flippa.com/search?filter[property_type][]=website&filter[profit_per_month][min]=500&sort_alias=most_relevant'
for r,fid in ids('flippa_parsed.json'):
    if fid in done: continue
    if r['type'] in ('Service','Marketing Agency') or fid in HOURS or fid in HALAL0 or fid in REVIEW or ((r['profit'] or 0)<=7000 and r['verified']):
        fl_add(r,srch,plat); done.add(fid)
for r,fid in ids('fl_social_parsed.json'):
    if fid in done: continue
    if fid in HOURS or fid in HALAL0 or (r['profit'] or 0)>=9000:
        r=dict(r); fl_add(r,'https://flippa.com/buy/social-media',lambda m,t:'Meta/Instagram/TikTok creator monetisation (account bans, algorithm)'); done.add(fid)
exec(open('/tmp/claude-0/s/723286500071/scratchpad/gen/part2.py').read())
exec(open("/tmp/claude-0/s/723286500071/scratchpad/gen/part3.py").read())
json.dump(out,open("/tmp/claude-0/s/723286500071/scratchpad/gen/all.json","w"));print(len(out))
