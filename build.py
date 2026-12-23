#!/usr/bin/env python3
"""python3 build.py -> docs/. Data: data/sba-7a-summary.json (made by data/analyze_sba_7a.py from SBA FOIA CSVs)."""
import os,json
V="October 21, 2026"; SITE="Small Business Buyer Guide"
S=json.load(open("data/sba-7a-summary.json"))
NAV=[("index.html","Home"),("evaluate-a-business-checklist.html","Checklist"),("sba-loan-chargeoff-rates-by-industry.html","Industry outcomes"),
     ("sba-acquisition-loans.html","Acquisition loans"),("sba-loan-size-and-terms-by-industry.html","Loan sizes & terms"),("what-small-businesses-sell-for.html","Sale prices")]
CSS="""*{box-sizing:border-box}body{margin:0;font:17px/1.6 system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1d232a;background:#fbfbf9}
header{background:#1f3b2d;color:#fff}header .w{display:flex;flex-wrap:wrap;gap:.4rem 1rem;align-items:center;padding:.7rem 1rem}header a{color:#fff;text-decoration:none}
.brand{font-weight:700;margin-right:auto}nav a{font-size:.93rem;opacity:.9}.w{max-width:800px;margin:0 auto;padding:1rem}h1{line-height:1.2;font-size:1.8rem}h2{margin-top:2rem;font-size:1.3rem}
.t{overflow-x:auto}table{border-collapse:collapse;width:100%;font-size:.93rem}th,td{border:1px solid #ccd;padding:.4rem .5rem;text-align:left}th{background:#eef2ee}td.n{text-align:right}
.note{background:#fff8e1;border-left:4px solid #e0a800;padding:.6rem .9rem;margin:1rem 0}.aff{border:2px dashed #9aa;padding:.6rem .9rem;margin:1rem 0;color:#556;font-size:.92rem}
.meta,.src{color:#556;font-size:.9rem}footer{border-top:1px solid #dde;margin-top:2rem;font-size:.88rem;color:#556}a{color:#0a58ca}li{margin:.25rem 0}"""
DISC='<div class="note"><strong>Not financial, legal, or tax advice.</strong> Independent site, not affiliated with the SBA, any lender, or any marketplace. Historical loan data describes past loans, not your deal.</div>'
def aff(slot): return f'<!-- AFFILIATE-SLOT:{slot} --><div class="aff">[Affiliate placeholder: {slot}. Not active.]</div>'
def page(fn,title,desc,body,sources=None,verified=V):
  nav=" ".join(f'<a href="{h}">{t}</a>' for h,t in NAV); src=""
  if sources: src='<h2>Sources</h2><ul class="src">'+"".join(f'<li><a href="{u}">{t}</a></li>' for t,u in sources)+f'</ul><p class="meta">Last verified: {verified}.</p>'
  open("docs/"+fn,"w").write(f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} | {SITE}</title><meta name="description" content="{desc}"><link rel="stylesheet" href="style.css"></head><body>
<header><div class="w"><a class="brand" href="index.html">{SITE}</a><nav>{nav}</nav></div></header><main class="w">{body}{DISC}{src}</main>
<footer><div class="w">{SITE}: independent, data-first guides for people buying a small business. <a href="disclaimer.html">Disclaimer</a> · <a href="affiliate-disclosure.html">Affiliate disclosure</a></div></footer></body></html>""")
FOIA="https://data.sba.gov/dataset/7a-504-foia"
BBS="https://www.bizbuysell.com/insight-report/"
SRC_SBA=[("SBA 7(a) & 504 FOIA loan-level data (files as of June 30, 2026) and data dictionary",FOIA),
         ("Our analysis script and summary output (GitHub)","https://github.com/mattski360/small-business-buyer-guide/tree/main/data")]
IND=[("238220","HVAC & plumbing contractors"),("561730","Landscaping services"),("811192","Car washes"),("812310","Coin-operated laundries & drycleaners"),("722513","Limited-service restaurants (comparison)"),("ALL","All 7(a) loans")]
m=lambda x:f"${x:,.0f}"; p=lambda x:f"{x:.1%}"; c=lambda x:f"{x:,}"
os.makedirs("docs",exist_ok=True); open("docs/style.css","w").write(CSS); open("docs/.nojekyll","w").write("")
METHOD="""<h2>How we calculated this</h2><ul><li>Source: SBA 7(a) FOIA loan-level files, data as of June 30, 2026.</li>
<li>Loans counted: every 7(a) loan with that NAICS code, <strong>excluding cancelled and undisbursed</strong> loans.</li>
<li>Charge-off rate (count) = loans with status "Charged Off" ÷ loans counted. Charge-off $ rate = total gross charge-off amount ÷ total gross approved amount.</li>
<li>SBA withholds the status of loans that are still active (FOIA Exemption 4), so younger cohorts look better than they will end up. That's why FY2010-2019 is our main cohort.</li></ul>"""

r10=S["fy10_19"]; r20=S["fy20p"]
rows="".join(f"<tr><td>{n}</td><td>{k if k!='ALL' else '—'}</td><td class=n>{c(r10[k]['n'])}</td><td class=n>{p(r10[k]['co_rate'])}</td><td class=n>{p(r10[k]['co_dollar'])}</td></tr>" for k,n in IND)
page("sba-loan-chargeoff-rates-by-industry.html","SBA loan charge-off rates by industry: HVAC, landscaping, car washes, laundromats",
 "How often SBA 7(a) loans made in FY2010-2019 were charged off, by industry, from SBA's own loan-level data.",
 f"""<h1>Which industries hold up? SBA 7(a) charge-off rates by industry</h1>
<p>Out of hundreds of thousands of SBA 7(a) loans made from fiscal 2010 to 2019, what share were eventually charged off (written off as a loss)? It's one rough, public signal of how businesses in an industry hold up under debt.</p>
<h2>FY2010-2019 loans</h2><div class=t><table><tr><th>Industry</th><th>NAICS</th><th>Loans</th><th>Charged off (count)</th><th>Charged off ($ of approved)</th></tr>{rows}</table></div>
<h2>What it shows</h2><ul>
<li>In this cohort, laundromats/drycleaners ({p(r10['812310']['co_rate'])}) and car washes ({p(r10['811192']['co_rate'])}) were charged off less often than all 7(a) loans ({p(r10['ALL']['co_rate'])}), and well below limited-service restaurants ({p(r10['722513']['co_rate'])}).</li>
<li>HVAC/plumbing and landscaping came in at {p(r10['238220']['co_rate'])} and {p(r10['561730']['co_rate'])} by count. Their dollar loss rates were higher than car washes or laundries, partly because those loans are smaller and shorter (see <a href="sba-loan-size-and-terms-by-industry.html">loan sizes &amp; terms</a>).</li>
<li>These numbers cover every use of loan funds (startups, expansions, acquisitions, real estate), not just business purchases. For purchases, see <a href="sba-acquisition-loans.html">acquisition loans</a>.</li></ul>
{METHOD}{aff("sba-lender-marketplace")}""",SRC_SBA)

def own_rows(R): return "".join(f"<tr><td>{n}</td><td class=n>{c(R[k]['own']['n'])}</td><td class=n>{m(R[k]['own']['median'])}</td><td class=n>{p(R[k]['own']['co_rate'])}</td></tr>" for k,n in IND)
page("sba-acquisition-loans.html","SBA loans to buy a business: counts, sizes, and outcomes by industry",
 "SBA 7(a) loans flagged 'Change of Ownership' by industry: how many, median size, and charge-off share, from SBA FOIA data.",
 f"""<h1>SBA loans used to buy a business, by industry</h1>
<p>SBA's loan data marks some loans with a business age of <strong>"Change of Ownership"</strong>, meaning the borrower bought an existing business. Here's how those loans break down.</p>
<h2>FY2020 to present (approved Oct 2019 to June 2026)</h2>
<div class=t><table><tr><th>Industry</th><th>Change-of-ownership loans</th><th>Median loan</th><th>Charged off so far</th></tr>{own_rows(r20)}</table></div>
<p class=meta>Most of these loans are still active, so their charge-off share will rise over time. Don't read the "so far" column as a final loss rate.</p>
<h2>FY2010-2019</h2>
<div class=t><table><tr><th>Industry</th><th>Change-of-ownership loans</th><th>Median loan</th><th>Charged off</th></tr>{own_rows(r10)}</table></div>
<p class=meta>Caution: far fewer FY2010-2019 loans carry the "Change of Ownership" label ({c(r10['ALL']['own']['n'])} vs {c(r20['ALL']['own']['n'])} since FY2020), and the business-age categories differ between the two files. It looks like the label wasn't used consistently in earlier years, so treat this older table as a small sample.</p>
<h2>Takeaways</h2><ul>
<li>Acquisition loans are much larger than the typical 7(a) loan. Since FY2020 the median change-of-ownership loan is {m(r20['ALL']['own']['median'])}, vs {m(r20['ALL']['median'])} for all 7(a) loans.</li>
<li>Car-wash acquisitions are the biggest of these industries (median {m(r20['811192']['own']['median'])}), likely because of land and equipment. That's our inference, not something the data states.</li></ul>
{METHOD}{aff("sba-acquisition-lender")}{aff("business-acquisition-financing-alt")}""",SRC_SBA)

trow=lambda R:"".join(f"<tr><td>{n}</td><td class=n>{m(R[k]['median'])}</td><td class=n>{R[k]['term']:.0f} mo</td><td class=n>{R[k]['rate']:.2f}%</td><td class=n>{R[k]['fixed_share']:.0%}</td></tr>" for k,n in IND)
page("sba-loan-size-and-terms-by-industry.html","SBA 7(a) loan sizes, terms, and rates by industry",
 "Median SBA 7(a) loan amount, term, initial interest rate, and fixed-rate share by industry, FY2010-2019 vs FY2020-present.",
 f"""<h1>SBA 7(a) loan sizes, terms and rates by industry</h1><p>How these industries actually got financed, from SBA's loan-level data. All figures are medians across loans (cancelled and undisbursed loans excluded).</p>
<h2>FY2020 to present</h2><div class=t><table><tr><th>Industry</th><th>Median loan</th><th>Median term</th><th>Median initial rate</th><th>Fixed-rate share</th></tr>{trow(r20)}</table></div>
<h2>FY2010-2019</h2><div class=t><table><tr><th>Industry</th><th>Median loan</th><th>Median term</th><th>Median initial rate</th><th>Fixed-rate share</th></tr>{trow(r10)}</table></div>
<ul><li>Car-wash loans have by far the longest median term ({r20['811192']['term']:.0f} months since FY2020), consistent with real estate being part of many deals (our inference).</li>
<li>Rates are the <em>initial</em> rate at approval. Most 7(a) loans here are variable rate, so the rate a borrower actually paid could differ.</li>
<li>Rates are higher in the FY2020+ cohort, which reflects the rate environment when those loans were made.</li></ul>
{aff("loan-calculator-or-lender")}""",SRC_SBA)

page("what-small-businesses-sell-for.html","What small businesses sell for: cash-flow multiples and median prices (Q3 2026)",
 "Median sale prices and average cash-flow multiples for U.S. small businesses from BizBuySell's Q3 2026 Insight Report.",
 """<h1>What small businesses sell for (Q3 2026)</h1>
<p>From BizBuySell's quarterly Insight Report, which is built from closed sales that brokers report voluntarily. It's the most widely cited public benchmark for Main Street deals, but it's a sample, not every sale.</p>
<h2>Q3 2026 headline numbers</h2><div class=t><table><tr><th>Metric</th><th>Value</th></tr>
<tr><td>Businesses reported sold</td><td>2,132</td></tr><tr><td>Median sale price</td><td>$350,000</td></tr>
<tr><td>Median cash flow</td><td>$156,000</td></tr><tr><td>Median revenue</td><td>$669,801</td></tr></table></div>
<h2>Average multiples by deal size</h2><div class=t><table><tr><th>Segment</th><th>Avg cash-flow multiple</th><th>Avg revenue multiple</th><th>Median price</th><th>Median cash flow</th></tr>
<tr><td>Sold above $1M</td><td>3.73x</td><td>0.97x</td><td>$1.8M</td><td>$559,000</td></tr>
<tr><td>Sold below $1M</td><td>2.30x</td><td>0.62x</td><td>$250,000</td><td>$123,000</td></tr></table></div>
<h2>By sector (where BizBuySell reported it)</h2><ul>
<li><strong>Service:</strong> 992 sales, median price $350,000, median cash flow $157,378.</li>
<li><strong>Manufacturing:</strong> median price $807,000, average cash-flow multiple 3.02x (highest of the major sectors).</li>
<li><strong>Restaurants:</strong> 358 sales, median price $235,000, average cash-flow multiple 2.39x.</li>
<li><strong>Retail:</strong> 417 sales, median price $272,500, median cash flow $119,285.</li></ul>
<p>One broker quoted in the report put it this way: "SDE multiples held steady near 2.0x–3.0x for main street businesses." That's an attributed opinion, not a computed statistic.</p>
<h2>How to use this</h2><ul><li>A multiple only means something once you know which earnings figure it's applied to. Confirm how the seller calculated cash flow and add-backs.</li>
<li>Smaller deals traded at noticeably lower multiples than larger ones in this quarter.</li></ul>
""" + aff("valuation-tool-or-marketplace"),
 [("BizBuySell Insight Report (Q3 2026)",BBS)])

page("evaluate-a-business-checklist.html","How to evaluate a small business for sale: a buyer's checklist",
 "A practical checklist for evaluating a small business for sale: earnings, customers, owner dependence, financing fit.",
 """<h1>How to evaluate a small business for sale</h1><p>A working checklist, roughly in the order you'll need it. Bring in a CPA and an attorney for the deal itself.</p>
<h2>1. First screen (before an NDA)</h2><ul><li>Asking price vs stated cash flow: compare to <a href="what-small-businesses-sell-for.html">published multiples</a>.</li>
<li>Industry track record: see <a href="sba-loan-chargeoff-rates-by-industry.html">SBA loan outcomes by industry</a>.</li><li>Why is the owner selling, and why now?</li><li>Is the location, license, or lease transferable?</li></ul>
<h2>2. Earnings quality</h2><ul><li>3 years of tax returns, P&amp;Ls and balance sheets, and whether they agree.</li><li>Every add-back to cash flow, documented and defensible.</li>
<li>Bank deposits reconciled to reported revenue.</li><li>Trend: growing, flat, or declining, and why.</li></ul>
<h2>3. Customers and revenue</h2><ul><li>Customer concentration: share of revenue from the top 1, 5 and 10 customers.</li><li>Recurring vs one-time revenue; contracts and whether they transfer.</li><li>Seasonality.</li></ul>
<h2>4. Owner dependence and people</h2><ul><li>What does the owner personally do each week? Who else can do it?</li><li>Key employees: tenure, pay vs market, likelihood they stay.</li><li>Will the seller agree to a transition period?</li></ul>
<h2>5. Assets and operations</h2><ul><li>Equipment age, condition, and replacement cost.</li><li>Lease terms remaining, renewal options, rent vs market.</li><li>Working capital and inventory needed at close.</li></ul>
<h2>6. Financing fit</h2><ul><li>Does cash flow cover debt payments with room to spare after paying yourself?</li><li>How much cash you'll put in, and whether the seller will carry a note.</li>
<li>What similar deals borrowed: see <a href="sba-acquisition-loans.html">SBA acquisition loans by industry</a>.</li></ul>
<h2>7. Before you close</h2><ul><li>Letter of intent terms, then a due diligence period.</li><li>Professional review of the financials (CPA) and purchase agreement (attorney).</li><li>Insurance, licenses and permits for the new owner.</li></ul>
""" + aff("diligence-or-qoe-service") + aff("deal-marketplace"))

# ---- Industry deep dives (content-plan items 1-3). Data: data/industry-deep-dives.json (made by data/analyze_industries.py) ----
D=json.load(open("data/industry-deep-dives.json")); V2="October 28, 2026"
CBP="https://www.census.gov/data/datasets/2023/econ/cbp/2023-cbp.html"
SRC_DD=[("SBA 7(a) & 504 FOIA loan-level data (files as of June 30, 2026)",FOIA),
        ("SBA 7(a)/504 FOIA data dictionary (loan status and field definitions)","https://data.sba.gov/sites/default/files/uploaded_resources/7a_504_foia_data_dictionary.xlsx"),
        ("U.S. Census Bureau, County Business Patterns 2023 (national and state files)",CBP),
        ("Census CBP methodology (noise flags, what's in scope)","https://www.census.gov/programs-surveys/cbp/technical-documentation/methodology.html"),
        ("Our analysis scripts and outputs (GitHub)","https://github.com/mattski360/small-business-buyer-guide/tree/main/data")]
A10=S["fy10_19"]["ALL"]; A20=S["fy20p"]["ALL"]; A20own=A20["own"]["n"]/A20["n"]
DDS=[("811111","auto-repair-shop-sba-loan-data.html","Auto repair shops","auto repair shop"),
     ("621210","dental-practice-sba-loan-data.html","Dental practices","dental practice"),
     ("541940","veterinary-clinic-sba-loan-data.html","Veterinary clinics","veterinary clinic"),
     ("561710","pest-control-business-sba-loan-data.html","Pest control companies","pest control company"),
     ("561720","janitorial-business-sba-loan-data.html","Janitorial services","janitorial company"),
     ("238210","electrical-contractor-sba-loan-data.html","Electrical contractors","electrical contractor"),
     ("238160","roofing-contractor-sba-loan-data.html","Roofing contractors","roofing contractor"),
     ("624410","daycare-child-care-sba-loan-data.html","Child care centers","child care center"),
     ("713940","fitness-center-gym-sba-loan-data.html","Fitness centers and gyms","fitness center or gym"),
     ("531130","self-storage-facility-sba-loan-data.html","Self-storage facilities","self-storage facility"),
     ("721110","hotel-motel-sba-loan-data.html","Hotels and motels","hotel or motel"),
     ("447110","gas-station-convenience-store-sba-loan-data.html","Gas stations with convenience stores","gas station with a convenience store"),
     ("238220","hvac-plumbing-contractor-sba-loan-data.html","Plumbing and HVAC contractors","plumbing or HVAC contractor"),
     ("561730","landscaping-business-sba-loan-data.html","Landscaping companies","landscaping company"),
     ("811192","car-wash-sba-loan-data.html","Car washes","car wash"),
     ("524210","insurance-agency-sba-loan-data.html","Insurance agencies and brokerages","insurance agency"),
     ("541211+541213","accounting-cpa-tax-prep-firm-sba-loan-data.html","Accounting, CPA and tax-prep firms","accounting or tax-prep firm"),
     ("445310","liquor-store-sba-loan-data.html","Liquor stores","liquor store"),
     ("446110","pharmacy-sba-loan-data.html","Pharmacies and drug stores","pharmacy"),
     ("722511+722513","restaurant-sba-loan-data.html","Full-service and limited-service restaurants","restaurant")]
V10="December 23, 2026"; V9="December 16, 2026"; V3="November 4, 2026"; V4="November 11, 2026"; V5="November 18, 2026"; VDATE={"561710":V3,"561720":V3,"238210":V3,"238160":V4,"624410":V4,"713940":V4,"531130":V5,"721110":V5,"447110":V5,"238220":"December 9, 2026","561730":"December 9, 2026","811192":V9,"524210":V9,"541211+541213":V9,"445310":V10,"446110":V10,"722511+722513":V10}
# Census BDS survival data (content-plan item 20). Data: data/bds-survival.json (made by data/analyze_bds.py)
BD=json.load(open("data/bds-survival.json")); V8="December 9, 2026"; B4={x["code"]:x for x in BD["naics4"]}
BDSU="https://www.census.gov/data/datasets/time-series/econ/bds/bds-datasets.html"
SRC_BDS_DD=[("U.S. Census Bureau, Business Dynamics Statistics 2023 release (firm age by 4-digit industry)",BDSU)]
nc=lambda code:code.replace("+"," and ")  # merged deep dives, e.g. "541211+541213"
dm=lambda x:m(x) if x is not None else "—"; dp=lambda x:p(x) if x is not None else "—"
def dd_body(code,name,one,intro,notes,extra=""):
  d=D[code]; a,b=d["7a_fy10_19"],d["7a_fy20p"]; e,f=d["504_fy10_19"],d["504_fy20p"]; us,ut=d["cbp_us"],d["cbp_ut"]
  others=" · ".join(f'<a href="{fn}">{nm}</a>' for c2,fn,nm,_ in DDS if c2!=code)
  return f"""<h1>Buying {('an ' if one[0] in 'aeiou' else 'a ')+one}? What SBA loan data and Census counts show</h1>
<p class=meta>NAICS {nc(code)} · SBA data as of June 30, 2026 · Census County Business Patterns 2023</p>
<p>{intro}</p>
<h2>SBA 7(a) loans to {name[0].lower()+name[1:]}</h2>
<div class=t><table><tr><th>Measure</th><th>FY2010-2019</th><th>FY2020 to June 2026</th><th>All 7(a), FY2010-2019</th></tr>
<tr><td>Loans (excl. cancelled/undisbursed)</td><td class=n>{c(a['n'])}</td><td class=n>{c(b['n'])}</td><td class=n>{c(A10['n'])}</td></tr>
<tr><td>Median loan</td><td class=n>{m(a['median'])}</td><td class=n>{m(b['median'])}</td><td class=n>{m(A10['median'])}</td></tr>
<tr><td>Median term</td><td class=n>{a['term']:.0f} mo</td><td class=n>{b['term']:.0f} mo</td><td class=n>{A10['term']:.0f} mo</td></tr>
<tr><td>Median initial rate</td><td class=n>{a['rate']:.2f}%</td><td class=n>{b['rate']:.2f}%</td><td class=n>{A10['rate']:.2f}%</td></tr>
<tr><td>Charged off (count)</td><td class=n>{p(a['co_rate'])}</td><td class=n>{p(b['co_rate'])} so far</td><td class=n>{p(A10['co_rate'])}</td></tr>
<tr><td>Charged off ($ of approved)</td><td class=n>{p(a['co_dollar'])}</td><td class=n>{p(b['co_dollar'])} so far</td><td class=n>{p(A10['co_dollar'])}</td></tr>
<tr><td>Franchise loans (share)</td><td class=n>{a['franchise_share']:.1%}</td><td class=n>{b['franchise_share']:.1%}</td><td class=n>—</td></tr></table></div>
<p class=meta>The FY2020+ charge-off figures will rise as those loans age; most are still active and their status is withheld by SBA. For a fair comparison, use the FY2010-2019 columns.</p>
<h2>Loans used to buy an existing {one}</h2>
<div class=t><table><tr><th>Measure</th><th>FY2010-2019</th><th>FY2020 to June 2026</th></tr>
<tr><td>"Change of Ownership" 7(a) loans</td><td class=n>{c(a['own_n'])}</td><td class=n>{c(b['own_n'])}</td></tr>
<tr><td>Share of this industry's 7(a) loans</td><td class=n>{a['own_share']:.1%}</td><td class=n>{b['own_share']:.1%} (all industries: {A20own:.1%})</td></tr>
<tr><td>Median acquisition loan</td><td class=n>{m(a['own_median'])}</td><td class=n>{m(b['own_median'])} (all industries: {m(A20['own']['median'])})</td></tr>
<tr><td>Median term</td><td class=n>{a['own_term']:.0f} mo</td><td class=n>{b['own_term']:.0f} mo</td></tr>
<tr><td>Charged off (count)</td><td class=n>{dp(a['own_co_rate'])}</td><td class=n>{dp(b['own_co_rate'])} so far</td></tr></table></div>
<p class=meta>The "Change of Ownership" label is used far more since FY2020 than before, so the FY2010-2019 column is a small, probably incomplete sample (see <a href="sba-acquisition-loans.html">acquisition loans</a>).</p>
<h2>SBA 504 loans (real estate and major equipment)</h2>
<div class=t><table><tr><th>Measure</th><th>FY2010-2019</th><th>FY2020 to June 2026</th><th>All 504, FY2010-2019</th></tr>
<tr><td>504 loans (excl. cancelled/not funded)</td><td class=n>{c(e['n'])}</td><td class=n>{c(f['n'])}</td><td class=n>{c(D['ALL504']['504_fy10_19']['n'])}</td></tr>
<tr><td>Median 504 (CDC) loan</td><td class=n>{m(e['median'])}</td><td class=n>{m(f['median'])}</td><td class=n>{m(D['ALL504']['504_fy10_19']['median'])}</td></tr>
<tr><td>Median term</td><td class=n>{e['term']:.0f} mo</td><td class=n>{f['term']:.0f} mo</td><td class=n>{D['ALL504']['504_fy10_19']['term']:.0f} mo</td></tr>
<tr><td>Charged off (count)</td><td class=n>{p(e['co_rate'])}</td><td class=n>{p(f['co_rate'])} so far</td><td class=n>{p(D['ALL504']['504_fy10_19']['co_rate'])}</td></tr></table></div>
<p class=meta>The 504 amount is SBA's CDC portion only. A bank first mortgage (in the data as third-party dollars) and the borrower's down payment fund the rest of the project.</p>
{extra}<h2>How big is the industry? (Census, 2023)</h2>
<div class=t><table><tr><th>Measure</th><th>United States</th><th>Utah</th></tr>
<tr><td>Establishments with employees</td><td class=n>{c(us['est'])}</td><td class=n>{c(ut['est'])}</td></tr>
<tr><td>Employees (mid-March)</td><td class=n>{c(us['emp'])}</td><td class=n>{c(ut['emp'])}</td></tr>
<tr><td>Employees per establishment (avg)</td><td class=n>{us['emp_per_est']:.1f}</td><td class=n>{ut['emp_per_est']:.1f}</td></tr>
<tr><td>Annual payroll per employee (avg)</td><td class=n>{m(us['pay_per_emp'])}</td><td class=n>{m(ut['pay_per_emp'])}</td></tr>
<tr><td>Establishments with fewer than 10 employees</td><td class=n>{us['share_under10']:.0%}</td><td class=n>{ut['share_under10']:.0%}</td></tr>
<tr><td>Establishments with 20+ employees</td><td class=n>{c(us['n20plus'])}</td><td class=n>{c(ut['n20plus'])}</td></tr></table></div>
<p class=meta>County Business Patterns counts only establishments with paid employees, so owner-only shops aren't included. Payroll per employee is total annual payroll ÷ mid-March employment (our calculation), which mixes full- and part-time staff.</p>
<h2>Utah</h2><p>SBA 7(a) loans with a Utah project location in this industry: {c(a['ut_n'])} in FY2010-2019 (median {dm(a['ut_median'])}) and {c(b['ut_n'])} from FY2020 to June 2026 (median {dm(b['ut_median'])}). SBA 504 loans in Utah: {c(e['ut_n'])} and {c(f['ut_n'])}. Small counts, so treat the Utah medians loosely.</p>
<h2>What it shows</h2><ul>{notes}</ul>
<h2>How we calculated this</h2><ul><li>SBA 7(a) and 504 FOIA loan-level files (as of June 30, 2026), filtered to NAICS {nc(code)}. Cancelled, undisbursed ("COMMIT") and 504 "NOT FUNDED" loans are excluded.</li>
<li>Charge-off rate (count) = loans with status "Charged Off" ÷ loans counted. Charge-off $ rate = gross charge-off amount ÷ gross approved amount.</li>
<li>Acquisition loans = loans whose BusinessAge field is "Change of Ownership". Franchise share = loans with any FranchiseCode.</li>
<li>Census figures are from the 2023 County Business Patterns national (cbp23us) and state (cbp23st) files, all legal forms of organization.</li>
<li>Covers every use of loan funds, not only purchases, unless labeled. Past loan outcomes don't predict any single deal.</li></ul>
<p>Other industry deep dives: {others}. See also <a href="sba-loan-chargeoff-rates-by-industry.html">charge-off rates by industry</a> and <a href="what-small-businesses-sell-for.html">what small businesses sell for</a>.</p>
{aff("sba-acquisition-lender")}"""
def dd(code):
  d=D[code]; a,b,us,ut=d["7a_fy10_19"],d["7a_fy20p"],d["cbp_us"],d["cbp_ut"]; e,f=d["504_fy10_19"],d["504_fy20p"]
  if code=="811111": return (
   f"There are about {c(us['est'])} auto repair shops with employees in the U.S. (Census, 2023), most of them small. Here's how SBA-backed loans to general automotive repair shops have been sized and how they turned out.",
   f"""<li>Auto repair loans charged off at {p(a['co_rate'])} by count in FY2010-2019, slightly below all 7(a) loans ({p(A10['co_rate'])}), and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall.</li>
<li>Buying a shop is a big part of this industry's SBA lending now: {b['own_share']:.1%} of FY2020+ auto repair 7(a) loans were change-of-ownership loans, vs {A20own:.1%} across all industries. The median acquisition loan was {m(b['own_median'])}.</li>
<li>These are small businesses: {us['share_under10']:.0%} of U.S. shops with employees had fewer than 10, averaging {us['emp_per_est']:.1f} employees. Inference (ours): with that few staff, many shops likely depend heavily on the owner, which matters for a buyer's transition plan.</li>
<li>About {b['franchise_share']:.0%} of FY2020+ auto repair 7(a) loans went to franchise locations, so most financed shops are independents.</li>""")
  if code=="621210": return (
   f"Here's what {c(a['n']+b['n'])} 7(a) loans since FY2010, plus 504 and Census data, say about financing and buying a practice.",
   f"""<li>Dental loans held up far better than average: {p(a['co_rate'])} charged off by count in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans, and only {p(a['co_dollar'])} of dollars.</li>
<li>Loans are large. The FY2020+ median 7(a) loan was {m(b['median'])}, and the median change-of-ownership loan was {m(b['own_median'])}.</li>
<li>Practice purchases were {b['own_share']:.1%} of FY2020+ dental 7(a) loans. Startups were a bigger group ({c(b['ages'].get('Startup, Loan Funds will Open Business',0))} loans flagged "Startup").</li>
<li>Utah payroll per employee ({m(ut['pay_per_emp'])}) was well below the U.S. figure ({m(us['pay_per_emp'])}) in 2023. This data doesn't say why (staff mix, part-time share, and how owner-dentists are paid could all play a part), so don't read it as a wage benchmark.</li>
<li>Franchise loans are rare here ({b['franchise_share']:.1%} since FY2020).</li>""")
  if code=="561710": return (
   f"Pest control is a route-based service business with about {c(us['est'])} U.S. companies with employees (Census, 2023). Here's what SBA 7(a) and 504 loan data say about how these companies get financed and bought, and how the loans turned out.",
   f"""<li>Pest control loans charged off less often than average by count: {p(a['co_rate'])} in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans. By dollars the loss rate ({p(a['co_dollar'])}) was close to the all-loan figure ({p(A10['co_dollar'])}).</li>
<li>Franchising has grown here: {b['franchise_share']:.0%} of FY2020+ pest control 7(a) loans went to franchise locations, up from {a['franchise_share']:.0%} in FY2010-2019. Startups were also a large group ({c(b['ages'].get('Startup, Loan Funds will Open Business',0))} FY2020+ loans flagged "Startup").</li>
<li>Buyouts were {b['own_share']:.1%} of FY2020+ pest control 7(a) loans, about the all-industry share ({A20own:.1%}), with a median acquisition loan of {m(b['own_median'])}. None of those {c(b['own_n'])} acquisition loans had been charged off as of June 2026, but most are still young.</li>
<li>Most companies are small: {us['share_under10']:.0%} of U.S. pest control establishments with employees had fewer than 10 ({ut['share_under10']:.0%} in Utah). Inference (ours): at that size, the customer list and service routes are much of what a buyer is paying for, so check how many customers are on recurring contracts.</li>
<li>Utah is a small sample ({c(ut['est'])} establishments; {c(b['ut_n'])} 7(a) loans since FY2020), so treat the Utah medians loosely.</li>""")
  if code=="561720": return (
   f"Commercial cleaning companies are a common first acquisition because they're inexpensive to buy into. Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing one and how those loans turned out.",
   f"""<li>Janitorial loans had a higher loss rate than average: {p(a['co_rate'])} charged off by count in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])}. That was the highest of our first six deep dives; roofing and fitness centers have since come in slightly higher.</li>
<li>Loans are small. The FY2010-2019 median 7(a) loan was {m(a['median'])} with a median {a['term']:.0f}-month term; since FY2020 the median is {m(b['median'])}.</li>
<li>Buying an existing company was {b['own_share']:.1%} of FY2020+ janitorial 7(a) loans, about the all-industry share ({A20own:.1%}), with a median acquisition loan of {m(b['own_median'])}. Franchise locations got {b['franchise_share']:.0%} of FY2020+ loans.</li>
<li>Payroll per employee was about {m(us['pay_per_emp'])} in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023), among the lowest of our deep dives (only gas stations, child care and fitness centers are lower). Census doesn't separate full- and part-time staff, so part-time cleaning shifts likely pull this down (our inference); don't read it as a wage rate.</li>
<li>Most establishments are small ({us['share_under10']:.0%} under 10 employees), but {c(us['n20plus'])} U.S. establishments had 20 or more, which is why the average is {us['emp_per_est']:.1f} employees. Inference (ours): with low switching costs for customers, contract length and customer concentration deserve extra diligence.</li>""")
  if code=="238210": return (
   f"Electrical contracting is one of the larger skilled trades, with about {c(us['est'])} U.S. contractors with employees (Census, 2023). Here's what SBA 7(a) and 504 loan data say about financing and buying one.",
   f"""<li>By count, electrical contractor loans charged off at about the all-loan rate: {p(a['co_rate'])} in FY2010-2019 vs {p(A10['co_rate'])}. By dollars the loss rate was higher ({p(a['co_dollar'])} of approved dollars charged off vs {p(A10['co_dollar'])} for all 7(a) loans).</li>
<li>Acquisition loans are big. The median FY2020+ change-of-ownership loan was {m(b['own_median'])}, above the all-industry median of {m(A20['own']['median'])} and among the highest of the service and trade businesses in our deep dives (behind roofing and veterinary clinics; asset-heavy self-storage, gas stations and hotels are higher). Buyouts were {b['own_share']:.1%} of this industry's FY2020+ 7(a) loans, below the all-industry share ({A20own:.1%}).</li>
<li>Franchising is rare ({b['franchise_share']:.1%} of FY2020+ loans), so nearly every financed contractor is independent.</li>
<li>Payroll per employee averaged {m(us['pay_per_emp'])} nationally and {m(ut['pay_per_emp'])} in Utah (2023). Utah contractors were bigger on average ({ut['emp_per_est']:.1f} employees vs {us['emp_per_est']:.1f} nationally).</li>
<li>Inference (ours): in a licensed trade, the business may depend on the owner's or a key employee's electrical license, so confirm who holds the license and whether that person stays after the sale. The loan data doesn't capture this.</li>
<li>SBA 504 loans, which usually finance a building or major equipment, numbered {c(d['504_fy20p']['n'])} since FY2020 with a median CDC portion of {m(d['504_fy20p']['median'])}.</li>""")
  if code=="238160": return (
   f"Roofing is a big, fragmented trade: about {c(us['est'])} U.S. roofing contractors with employees (Census, 2023), {us['share_under10']:.0%} of them with fewer than 10 people. Here's what SBA 7(a) and 504 loan data say about financing and buying one, and how those loans turned out.",
   f"""<li>Roofing had the weakest loan record of our deep dives by dollars: {p(a['co_dollar'])} of approved FY2010-2019 dollars were charged off vs {p(A10['co_dollar'])} for all 7(a) loans. By count, {p(a['co_rate'])} were charged off vs {p(A10['co_rate'])} overall (about tied with fitness centers for highest).</li>
<li>Acquisition loans are large: the median FY2020+ change-of-ownership loan was {m(b['own_median'])}, the highest of our deep dives (veterinary clinics are close behind), vs {m(A20['own']['median'])} across all industries. Buyouts were {b['own_share']:.1%} of this industry's FY2020+ 7(a) loans.</li>
<li>Older acquisition data is thin: only {c(a['own_n'])} FY2010-2019 roofing loans carry the "Change of Ownership" label, so don't lean on that column.</li>
<li>Franchising is new here: {b['franchise_share']:.1%} of FY2020+ roofing 7(a) loans went to franchise locations, up from {a['franchise_share']:.1%} in FY2010-2019.</li>
<li>Utah roofers were a bit bigger on average ({ut['emp_per_est']:.1f} employees vs {us['emp_per_est']:.1f} nationally), with lower payroll per employee ({m(ut['pay_per_emp'])} vs {m(us['pay_per_emp'])}).</li>
<li>Inference (ours): roofing revenue can swing with weather and storm seasons, which may help explain the higher loss rates. Ask a seller for several years of monthly revenue, not just annual totals. The loan data doesn't show this directly.</li>""")
  if code=="624410": return (
   f"Child care centers are one of the most SBA-financed service businesses. Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus {c(d['504_fy10_19']['n']+d['504_fy20p']['n'])} 504 loans and Census counts, show about financing and buying one.",
   f"""<li>Child care loans held up well: {p(a['co_rate'])} charged off by count in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans, and only {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])}.</li>
<li>Buying an existing center is common: {b['own_share']:.1%} of FY2020+ child care 7(a) loans were change-of-ownership loans, above the all-industry share ({A20own:.1%}). The median acquisition loan was {m(b['own_median'])}.</li>
<li>Startups are a big group too ({c(b['ages'].get('Startup, Loan Funds will Open Business',0))} FY2020+ loans flagged "Startup"), and franchise locations got {b['franchise_share']:.0%} of FY2020+ loans.</li>
<li>Real estate shows up often (our inference from the loan types): SBA 504 loans, which usually finance a building, numbered {c(d['504_fy20p']['n'])} since FY2020 with a median CDC portion of {m(d['504_fy20p']['median'])}, and the median FY2010-2019 7(a) acquisition loan had a {a['own_term']:.0f}-month term.</li>
<li>Payroll per employee was about {m(us['pay_per_emp'])} in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023). Census mixes full- and part-time staff, so don't read that as a wage rate. Inference (ours): with staffing ratios set by state licensing rules, labor cost and staff turnover deserve close diligence.</li>""")
  if code=="713940": return (
   f"Gyms and fitness centers are mostly financed as new openings, and a large share are franchises. Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing and buying one.",
   f"""<li>Fitness loans charged off at {p(a['co_rate'])} by count in FY2010-2019, the highest of our deep dives (about tied with roofing) and well above all 7(a) loans ({p(A10['co_rate'])}). By dollars, {p(a['co_dollar'])} were charged off vs {p(A10['co_dollar'])} overall.</li>
<li>Startups dominate: {c(b['ages'].get('Startup, Loan Funds will Open Business',0))} of {c(b['n'])} FY2020+ fitness 7(a) loans were flagged "Startup", and {b['franchise_share']:.0%} went to franchise locations, among the highest franchise shares of our deep dives (only hotels and gas stations, where fuel-supply agreements count as franchises, are higher).</li>
<li>Buying an existing gym is less common: change-of-ownership loans were {b['own_share']:.1%} of FY2020+ loans (all industries: {A20own:.1%}), with a median acquisition loan of {m(b['own_median'])}, well below the all-industry median of {m(A20['own']['median'])}.</li>
<li>Payroll per employee was the lowest of our deep dives: about {m(us['pay_per_emp'])} in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023). Inference (ours): part-time trainers and front-desk staff likely pull this down; it isn't a wage rate.</li>
<li>Utah gyms were bigger on average ({ut['emp_per_est']:.1f} employees vs {us['emp_per_est']:.1f} nationally). Inference (ours): with membership revenue, check member counts, churn and how much revenue is prepaid before you buy.</li>""")
  if code=="531130": return (
   f"Self-storage is a real-estate-heavy business with very few employees. Here's what {c(a['n']+b['n'])} SBA 7(a) loans and {c(e['n']+f['n'])} SBA 504 loans since FY2010, plus Census counts, show about financing and buying a facility (NAICS 531130, lessors of miniwarehouses and self-storage units).",
   f"""<li>Self-storage loans had the lowest loss record of all our deep dives: {p(a['co_rate'])} charged off by count in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans, and just {a['co_dollar']:.2%} of approved dollars.</li>
<li>Many loans fund new construction: {c(b['ages'].get('Startup, Loan Funds will Open Business',0))} of {c(b['n'])} FY2020+ 7(a) loans and {c(f['ages'].get('Startup, Loan Funds will Open Business',0))} of {c(f['n'])} FY2020+ 504 loans were flagged "Startup".</li>
<li>Buyouts were {b['own_share']:.1%} of FY2020+ 7(a) loans (all industries: {A20own:.1%}), with a median acquisition loan of {m(b['own_median'])} and a median {b['own_term']:.0f}-month term. Inference (ours): a 25-year term is consistent with the loan mostly financing land and buildings; the data doesn't break out what each loan paid for.</li>
<li>Franchising is uncommon ({b['franchise_share']:.1%} of FY2020+ 7(a) loans), and most of those franchise loans were portable-storage brands (UNITS, MI-BOX, Go Mini's) by SBA's FranchiseName field, not storage-facility brands.</li>
<li>Staffing is minimal: {us['emp_per_est']:.1f} employees per establishment on average in the U.S. ({ut['emp_per_est']:.1f} in Utah), and {us['share_under10']:.0%} had fewer than 10 employees. Census counts only establishments with paid employees, so unstaffed or owner-run facilities aren't in these numbers. Inference (ours): with labor this light, value rests mostly on occupancy, rental rates and the real estate itself.</li>
<li>Utah: {c(ut['est'])} establishments with employees (2023); {c(a['ut_n']+b['ut_n'])} 7(a) and {c(e['ut_n']+f['ut_n'])} 504 loans since FY2010.</li>""")
  if code=="721110": return (
   f"Hotels and motels are one of the biggest uses of SBA lending, and the loans are large. Here's what {c(a['n']+b['n'])} SBA 7(a) loans and {c(e['n']+f['n'])} SBA 504 loans since FY2010, plus Census counts, show about financing and buying one.",
   f"""<li>These are the largest loans in our deep dives: the median FY2020+ 7(a) loan was {m(b['median'])}, and the median change-of-ownership loan was {m(b['own_median'])} (all industries: {m(A20['own']['median'])}).</li>
<li>Buying an existing property is common: change-of-ownership loans were {b['own_share']:.1%} of FY2020+ hotel 7(a) loans vs {A20own:.1%} across all industries.</li>
<li>Most financed hotels carry a brand: {b['franchise_share']:.0%} of FY2020+ 7(a) loans had a franchise code, the highest share of our deep dives. The most common brands in SBA's FranchiseName field were Quality Inn, Super 8, Days Inn, Motel 6 and Best Western.</li>
<li>Losses: {p(a['co_rate'])} of FY2010-2019 7(a) hotel loans were charged off by count ({p(a['co_dollar'])} of dollars) vs {p(A10['co_rate'])} ({p(A10['co_dollar'])}) for all 7(a) loans. FY2010-2019 504 hotel loans charged off at {p(e['co_rate'])} vs {p(D['ALL504']['504_fy10_19']['co_rate'])} for all 504 loans.</li>
<li>Hotels are staffing-heavy: {us['emp_per_est']:.1f} employees per establishment in the U.S. and {ut['emp_per_est']:.1f} in Utah (2023), with payroll per employee of about {m(us['pay_per_emp'])} nationally and {m(ut['pay_per_emp'])} in Utah. Census mixes full- and part-time staff, so that isn't a wage rate.</li>
<li>Utah: {c(ut['est'])} establishments with employees; {c(b['ut_n'])} 7(a) loans since FY2020 (median {dm(b['ut_median'])}). Inference (ours): at these loan sizes, a buyer with a budget under about $1 million is mostly looking at small independent or economy-brand motels; check the brand's property-improvement requirements before pricing a deal.</li>""")
  if code=="447110": return (
   f"Gas stations with convenience stores are a common SBA acquisition. Here's what {c(a['n']+b['n'])} SBA 7(a) loans and {c(e['n']+f['n'])} SBA 504 loans since FY2010, plus Census counts, show. SBA files use both the 2017 code (447110) and the 2022 code (457110); we combined them.",
   f"""<li>Losses were below average: {p(a['co_rate'])} of FY2010-2019 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])}. FY2010-2019 504 loans charged off at {p(e['co_rate'])} vs {p(D['ALL504']['504_fy10_19']['co_rate'])} for all 504 loans.</li>
<li>Buyouts are a big share of the business: change-of-ownership loans were {b['own_share']:.1%} of FY2020+ 7(a) loans (all industries: {A20own:.1%}), with a median acquisition loan of {m(b['own_median'])} over a median {b['own_term']:.0f} months.</li>
<li>About half of FY2020+ loans ({b['franchise_share']:.0%}, up from {a['franchise_share']:.0%} in FY2010-2019) carried a franchise code, but the top "franchises" in SBA's FranchiseName field are fuel-supply and branded-reseller agreements (Chevron, Sunoco, ARCO/ampm, Phillips 66), not classic franchises.</li>
<li>The median FY2020+ initial rate was {b['rate']:.2f}%, and only {b['fixed_share']:.0%} of loans were fixed-rate.</li>
<li>Payroll per employee was about {m(us['pay_per_emp'])} in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023), the second lowest of our deep dives after fitness centers. Utah stations were bigger on average ({ut['emp_per_est']:.1f} employees vs {us['emp_per_est']:.1f} nationally) and fewer were under 10 employees ({ut['share_under10']:.0%} vs {us['share_under10']:.0%}). Census payroll mixes full- and part-time staff.</li>
<li>Inference (ours): the fuel-supply contract's term, pricing and any brand-imaging obligations, plus the environmental condition of the underground tanks, can matter as much as store sales; ask for them early.</li>""")
  if code=="238220": return (
   f"Plumbing, heating and air-conditioning contractors are one NAICS code (238220), so SBA and Census data can't split HVAC from plumbing. With about {c(us['est'])} U.S. companies with employees (Census, 2023), it's one of the biggest skilled trades. Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing and buying one.",
   f"""<li>Losses were a bit below average by count: {p(a['co_rate'])} of FY2010-2019 7(a) loans were charged off vs {p(A10['co_rate'])} for all 7(a) loans, close to electrical contractors ({p(D['238210']['7a_fy10_19']['co_rate'])}) and well below roofing ({p(D['238160']['7a_fy10_19']['co_rate'])}). By dollars the loss rate ({p(a['co_dollar'])}) was above the all-loan figure ({p(A10['co_dollar'])}).</li>
<li>Buyouts are now a big part of this industry's SBA lending: {b['own_share']:.1%} of FY2020+ 7(a) loans were change-of-ownership loans (all industries: {A20own:.1%}), up from {a['own_share']:.1%} labeled that way in FY2010-2019. The median acquisition loan was {m(b['own_median'])} over a median {b['own_term']:.0f} months, and {p(b['own_co_rate'])} of those {c(b['own_n'])} loans had been charged off as of June 2026 (most are still young).</li>
<li>Loans got bigger: the median 7(a) loan rose from {m(a['median'])} (FY2010-2019) to {m(b['median'])} (FY2020+). The median FY2020+ initial rate was {b['rate']:.2f}%, and only {b['fixed_share']:.0%} of loans were fixed-rate.</li>
<li>Payroll per employee was about {m(us['pay_per_emp'])} in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023), among the highest of our deep dives (only electrical contractors were higher). Franchises are rare ({b['franchise_share']:.1%} of FY2020+ loans).</li>
<li>Survival: {B4['2382']['s5_2023']:.0%} of building equipment contractor firms (NAICS 2382, which groups electrical, plumbing and HVAC contractors) founded in 2018 were still operating in 2023, vs {BD['us']['s5_2023']:.0%} for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>).</li>
<li>Inference (ours): technicians and any recurring maintenance agreements are much of what a buyer pays for, so ask how many techs would stay after the sale, and check whether the contractor license depends on the selling owner.</li>""")
  if code=="561730": return (
   f"Landscaping is one of the cheapest service businesses to get into and one of the most common, with about {c(us['est'])} U.S. companies with employees (Census, 2023). Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing and buying one.",
   f"""<li>Losses were a bit below average by count: {p(a['co_rate'])} of FY2010-2019 7(a) loans were charged off vs {p(A10['co_rate'])} for all 7(a) loans. By dollars the loss rate ({p(a['co_dollar'])}) was above the all-loan figure ({p(A10['co_dollar'])}), and both rates were in line with HVAC/plumbing ({p(D['238220']['7a_fy10_19']['co_rate'])} and {p(D['238220']['7a_fy10_19']['co_dollar'])}).</li>
<li>These are the smallest loans of our deep dives: the FY2010-2019 median 7(a) loan was {m(a['median'])}, and {m(b['median'])} since FY2020.</li>
<li>Change-of-ownership loans were {b['own_share']:.1%} of FY2020+ landscaping 7(a) loans (all industries: {A20own:.1%}), with a median acquisition loan of {m(b['own_median'])}. {p(b['own_co_rate'])} of those {c(b['own_n'])} loans had been charged off as of June 2026, but most are still young. Franchise locations got {b['franchise_share']:.1%} of FY2020+ loans.</li>
<li>Most companies are small: {us['share_under10']:.0%} of U.S. establishments with employees had fewer than 10 (average {us['emp_per_est']:.1f} employees; {ut['emp_per_est']:.1f} in Utah). Utah payroll per employee ({m(ut['pay_per_emp'])}) was slightly above the U.S. figure ({m(us['pay_per_emp'])}) in 2023.</li>
<li>Survival: {B4['5617']['s5_2023']:.0%} of firms in services to buildings (NAICS 5617, which includes landscaping, janitorial and pest control) founded in 2018 were still operating in 2023, and {B4['5617']['s1_2023']:.0%} of 2022 startups made it one year, the lowest one-year rate of the 20 industries on our <a href="business-survival-rates-by-industry.html">survival rates page</a> (Census BDS, our calculation).</li>
<li>Inference (ours): this work is seasonal, and Census counts employees in mid-March, so peak-season crews are probably undercounted. Ask for revenue by month, the share from recurring maintenance contracts vs one-off installs, and the age of the trucks and equipment that come with the deal.</li>""")
  if code=="811192": return (
   f"About {c(us['est'])} U.S. car wash locations had employees in 2023 (Census), and SBA-backed loans to them are among the largest and longest of our deep dives. Here's what {c(a['n']+b['n'])} SBA 7(a) loans and {c(e['n']+f['n'])} 504 loans since FY2010, plus Census counts, show about financing and buying one.",
   f"""<li>Losses were below average: {p(a['co_rate'])} of FY2010-2019 car wash 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and only {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall.</li>
<li>Loans are big and long: the FY2010-2019 median 7(a) loan was {m(a['median'])} (all 7(a): {m(A10['median'])}) with a median term of {a['term']:.0f} months, and the FY2020+ median term was {b['term']:.0f} months. Inference (ours): terms that long are consistent with land and buildings being part of many of these loans; the data doesn't say what each loan financed.</li>
<li>Buying an existing wash: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of the industry's loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])}. {p(b['own_co_rate'])} had been charged off as of June 2026, but most are still young.</li>
<li>Building new is common too: {c(b['ages'].get('Startup, Loan Funds will Open Business',0))} FY2020+ 7(a) loans were flagged "Startup", and car washes also used SBA 504 often ({c(f['n'])} 504 loans since FY2020, median CDC portion {m(f['median'])}). Franchise locations got only {b['franchise_share']:.1%} of FY2020+ 7(a) loans.</li>
<li>Payroll per employee is among the lowest of our deep dives: {m(us['pay_per_emp'])} of annual payroll per employee in the U.S. ({m(ut['pay_per_emp'])} in Utah), with an average of {us['emp_per_est']:.1f} employees per U.S. location, our calculation from Census CBP. Inference (ours): that payroll level suggests many part-time or seasonal workers; ask for staffing by month.</li>
<li>Survival: {B4['8111']['s5_2023']:.0%} of automotive repair and maintenance firms (NAICS 8111, which includes car washes along with repair shops) founded in 2018 were still operating in 2023, vs {BD['us']['s5_2023']:.0%} for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>). BDS doesn't break out car washes alone.</li>
<li>Inference (ours): with this much of the price tied to the site and equipment, check whether the real estate is included or leased, the age of the wash equipment, water and sewer costs, and the share of revenue from monthly memberships vs single washes.</li>""")
  if code=="524210": return (
   f"Insurance agencies are mostly small offices (about {c(us['est'])} U.S. locations with employees in 2023, {us['share_under10']:.0%} of them with fewer than 10 people, per Census). Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing and buying an agency or brokerage.",
   f"""<li>Losses were below average: {p(a['co_rate'])} of FY2010-2019 insurance agency 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall.</li>
<li>Agency purchases are a big share of SBA lending here: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of the industry's loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])} and a median term of {b['own_term']:.0f} months. {p(b['own_co_rate'])} had been charged off as of June 2026, but most are still young.</li>
<li>Overall loan sizes are moderate: the FY2020+ median 7(a) loan was {m(b['median'])}, up from {m(a['median'])} in FY2010-2019. Franchise locations got {b['franchise_share']:.1%} of FY2020+ loans.</li>
<li>Payroll per employee is high compared with most of our deep dives: {m(us['pay_per_emp'])} of annual payroll per employee in the U.S. and {m(ut['pay_per_emp'])} in Utah (2023, our calculation from Census CBP), with an average of {us['emp_per_est']:.1f} employees per location. Utah had {c(ut['est'])} agency and brokerage locations with employees.</li>
<li>SBA 504 loans (real estate or major equipment) were less common and rarely lost money: {c(e['n'])} in FY2010-2019 with {p(e['co_rate'])} charged off, and {c(f['n'])} since FY2020.</li>
<li>Survival: {B4['5242']['s5_2023']:.0%} of insurance agency and brokerage firms (NAICS 5242) founded in 2018 were still operating in 2023, vs {BD['us']['s5_2023']:.0%} for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>).</li>
<li>Inference (ours): what a buyer is really paying for is the book of business. Ask for policy retention by year, revenue by carrier and line (personal vs commercial), whether the carrier appointments and contracts transfer to a new owner, and whether the seller actually owns the book (some captive agency contracts limit that).</li>""")
  if code=="541211+541213":
    pu,pt=us["parts"],ut["parts"]; ppe=lambda x:m(x["payroll_k"]*1000/x["emp"])
    return (
   f"This page combines offices of certified public accountants (NAICS 541211) and tax preparation services (NAICS 541213). Together they had about {c(us['est'])} U.S. locations with employees in 2023 (Census). Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010, plus 504 and Census data, show about financing and buying a firm.",
   f"""<li>Losses were a bit below average by count but not by dollars: {p(a['co_rate'])} of FY2010-2019 7(a) loans were charged off vs {p(A10['co_rate'])} for all 7(a) loans, while the dollar loss rate ({p(a['co_dollar'])}) was above the all-loan figure ({p(A10['co_dollar'])}).</li>
<li>Buying a practice is common: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of these firms' loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])}. Only {p(b['own_co_rate'])} had been charged off as of June 2026, but most are still young.</li>
<li>Loans are smaller than average: the FY2010-2019 median 7(a) loan was {m(a['median'])} (all 7(a): {m(A10['median'])}) with a median term of {a['term']:.0f} months; the FY2020+ median was {m(b['median'])}. Franchise locations got {b['franchise_share']:.1%} of FY2020+ loans.</li>
<li>The two codes are very different businesses. CPA offices: {c(pu['541211']['est'])} U.S. locations and {ppe(pu['541211'])} of annual payroll per employee. Tax preparation services: {c(pu['541213']['est'])} locations and {ppe(pu['541213'])} per employee. In Utah: {c(pt['541211']['est'])} CPA offices ({ppe(pt['541211'])} per employee) and {c(pt['541213']['est'])} tax preparation locations ({ppe(pt['541213'])} per employee). Our calculation from Census CBP 2023; Census flags employment for NAICS 541213 as having moderate noise (flag H, 2-5%).</li>
<li>Inference (ours): Census counts employees in mid-March, during tax season, and the low payroll per employee at tax preparation firms is consistent with many seasonal or part-time workers. Ask for revenue and staffing by month.</li>
<li>Survival: {B4['5412']['s5_2023']:.0%} of accounting, tax prep and payroll firms (NAICS 5412, which also includes payroll services) founded in 2018 were still operating in 2023, vs {BD['us']['s5_2023']:.0%} for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>).</li>
<li>Inference (ours): clients follow people, so ask what share of revenue comes from clients the selling owner personally handles, client retention over the last 3 years, and whether the seller will stay through at least one tax season.</li>""")
  if code=="445310": return (
   f"Beer, wine and liquor stores had about {c(us['est'])} U.S. locations with employees in 2023 (Census), most of them small independent shops. Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010 (combining 2017 NAICS 445310 and 2022 NAICS 445320), plus 504 and Census data, show about financing and buying one.",
   f"""<li>Losses were well below average: {p(a['co_rate'])} of FY2010-2019 liquor store 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall. SBA 504 loans had {p(e['co_rate'])} charged off across {c(e['n'])} FY2010-2019 loans and {p(f['co_rate'])} across {c(f['n'])} FY2020+ loans.</li>
<li>Buying an existing store is a major share of SBA lending here: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of the industry's loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])} and a median term of {b['own_term']:.0f} months. Only {p(b['own_co_rate'])} had been charged off as of June 2026, though most are still young.</li>
<li>Almost every financed store is independent: franchise locations accounted for only {b['franchise_share']:.1%} of FY2020+ 7(a) loans ({a['franchise_share']:.1%} in FY2010-2019).</li>
<li>These are small retail shops: {us['share_under10']:.0%} of U.S. stores with employees had fewer than 10 people, averaging {us['emp_per_est']:.1f} employees and {m(us['pay_per_emp'])} in annual payroll per employee (2023, our calculation from Census CBP, which mixes full- and part-time staff).</li>
<li>Utah counts are tiny ({c(ut['est'])} establishments, {c(a['ut_n'])} 7(a) loan in FY2010-2019, {c(b['ut_n'])} since FY2020, and {c(f['ut_n'])} 504 loan since FY2020), and Census flags Utah employment as having high noise (flag J, 5% or more). Inference (ours): Utah is a liquor-control state where retail spirits are largely state-run, which limits private liquor store counts and SBA lending there.</li>
<li>Survival: {B4['4453']['s5_2023']:.0%} of beer, wine and liquor store firms (NAICS 4453) founded in 2018 were still operating in 2023, well above the {BD['us']['s5_2023']:.0%} rate for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>).</li>
<li>Note on NAICS codes: SBA moved new loans from 2017 NAICS 445310 to 2022 NAICS 445320; we merged both in the SBA tables, while Census CBP 2023 still uses 445310.</li>
<li>Inference (ours): in states with private retail licensing, state and municipal liquor-license caps and transfer rules can drive much of a store's value. Verify license transferability, inventory valuation (usually priced separately at closing), lease assignability, and proximity to competing retailers.</li>""")
  if code=="446110": return (
   f"Pharmacies and drug stores had about {c(us['est'])} U.S. locations with employees in 2023 (Census, which includes both independent and chain locations). Here's what {c(a['n']+b['n'])} SBA 7(a) loans since FY2010 (combining 2017 NAICS 446110 and 2022 NAICS 456110), plus 504 and Census data, show about financing and buying a pharmacy.",
   f"""<li>Losses were below average: {p(a['co_rate'])} of FY2010-2019 pharmacy 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall. SBA 504 loans were less common ({c(e['n'])} in FY2010-2019 with {p(e['co_rate'])} charged off, and {c(f['n'])} since FY2020).</li>
<li>Buyouts are large: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of the industry's loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])} (FY2010-2019 median: {m(a['own_median'])}) over a median {b['own_term']:.0f} months. {p(b['own_co_rate'])} of FY2020+ acquisition loans had been charged off as of June 2026 (most are still young).</li>
<li>Most financed pharmacies are independents: franchise locations got {b['franchise_share']:.1%} of FY2020+ 7(a) loans ({a['franchise_share']:.1%} in FY2010-2019).</li>
<li>Establishments are larger and better-paid than most retail: {us['emp_per_est']:.1f} employees per U.S. location on average ({ut['emp_per_est']:.1f} in Utah), with {m(us['pay_per_emp'])} in annual payroll per employee nationally ({m(ut['pay_per_emp'])} in Utah, 2023, our calculation from Census CBP). Only {us['share_under10']:.0%} of U.S. locations had fewer than 10 employees, partly because CBP includes chain drugstores alongside independents.</li>
<li>Survival: {B4['4461']['s5_2023']:.0%} of health and personal care store firms (NAICS 4461, which includes pharmacies along with optical, cosmetics and supplement stores) founded in 2018 were still operating in 2023, close to {BD['us']['s5_2023']:.0%} for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>). BDS doesn't break out pharmacies alone.</li>
<li>Note on NAICS codes: SBA moved new loans from 2017 NAICS 446110 to 2022 NAICS 456110; we merged both in the SBA tables, while Census CBP 2023 still uses 446110.</li>
<li>Inference (ours): independent pharmacy cash flow depends heavily on PBM (pharmacy benefit manager) reimbursement rates, DIR/clawback terms, payer mix (Medicare Part D, Medicaid, commercial, cash/compounding), and prescription-volume trends. Also verify DEA registration, state board of pharmacy licensing, and whether payer contracts transfer cleanly at closing.</li>""")
  if code=="722511+722513":
    pu,pt=us["parts"],ut["parts"]; ppe=lambda x:m(x["payroll_k"]*1000/x["emp"])
    s10,s20=d["7a_fy10_19_split"],d["7a_fy20p_split"]
    srow=lambda lbl,k:f"<tr><td>{lbl}</td><td class=n>{c(s10[k]['n'])}</td><td class=n>{m(s10[k]['median'])}</td><td class=n>{p(s10[k]['co_rate'])}</td><td class=n>{p(s10[k]['co_dollar'])}</td><td class=n>{c(s20[k]['n'])}</td><td class=n>{m(s20[k]['median'])}</td><td class=n>{m(s20[k]['own_median'])}</td></tr>"
    extra=f"""<h2>Full-service vs. limited-service, and franchise vs. independent (7(a))</h2>
<div class=t><table><tr><th>Segment</th><th>FY10-19 loans</th><th>FY10-19 median</th><th>FY10-19 chg-off (cnt)</th><th>FY10-19 chg-off ($)</th><th>FY20+ loans</th><th>FY20+ median</th><th>FY20+ buyout median</th></tr>
{srow("All franchise restaurants","franchise")}
{srow("All independent restaurants","independent")}
{srow("Full-service (722511) — all","722511")}
{srow("Full-service — franchise","722511_fr")}
{srow("Full-service — independent","722511_ind")}
{srow("Limited-service (722513) — all","722513")}
{srow("Limited-service — franchise","722513_fr")}
{srow("Limited-service — independent","722513_ind")}</table></div>
<p class=meta>Franchise = any SBA FranchiseCode present. FY2020+ buyout median is for loans marked "Change of Ownership". See also our cross-industry <a href="franchise-vs-independent-sba-loan-outcomes.html">franchise vs. independent SBA outcomes</a> page.</p>"""
    return (
   f"This page combines full-service restaurants (NAICS 722511) and limited-service restaurants (NAICS 722513). Together they had about {c(us['est'])} U.S. locations with employees in 2023 (Census) and {c(a['n']+b['n'])} SBA 7(a) loans since FY2010 — the highest loan volume of our industry deep dives. Here's what SBA 7(a), 504 and Census data show, including the franchise vs. independent split.",
   f"""<li>Losses were above average: {p(a['co_rate'])} of FY2010-2019 restaurant 7(a) loans were charged off by count vs {p(A10['co_rate'])} for all 7(a) loans, and {p(a['co_dollar'])} of dollars vs {p(A10['co_dollar'])} overall. Limited-service ({p(s10['722513']['co_rate'])}) had a higher loss rate than full-service ({p(s10['722511']['co_rate'])}).</li>
<li>Franchise restaurant loans lost money more often than independent ones in FY2010-2019: {p(s10['franchise']['co_rate'])} charged off by count ({p(s10['franchise']['co_dollar'])} by dollars) across {c(s10['franchise']['n'])} franchise loans vs {p(s10['independent']['co_rate'])} ({p(s10['independent']['co_dollar'])} by dollars) across {c(s10['independent']['n'])} independent loans. That held inside both full-service ({p(s10['722511_fr']['co_rate'])} franchise vs {p(s10['722511_ind']['co_rate'])} independent) and limited-service ({p(s10['722513_fr']['co_rate'])} vs {p(s10['722513_ind']['co_rate'])}).</li>
<li>Franchise loans are also roughly twice as large: FY2020+ median {m(s20['franchise']['median'])} vs {m(s20['independent']['median'])} for independents. Nearly half of limited-service 7(a) loans ({s20['722513']['franchise_share']:.1%} since FY2020) went to franchises, compared with {s20['722511']['franchise_share']:.1%} for full-service.</li>
<li>Buying an existing restaurant: {c(b['own_n'])} FY2020+ 7(a) loans ({b['own_share']:.1%} of restaurant loans; all industries: {A20own:.1%}) were change-of-ownership loans, with a median of {m(b['own_median'])} ({m(s20['722511']['own_median'])} full-service, {m(s20['722513']['own_median'])} limited-service). In FY2010-2019, the smaller sample of change-of-ownership loans flipped the overall franchise pattern: {p(s10['franchise']['own_co_rate'])} charged off for franchise buyouts ({c(s10['franchise']['own_n'])} loans) vs {p(s10['independent']['own_co_rate'])} for independent buyouts ({c(s10['independent']['own_n'])} loans).</li>
<li>Heavy staffing, low payroll per employee: {c(pu['722511']['est'])} U.S. full-service locations ({ppe(pu['722511'])} payroll per employee) and {c(pu['722513']['est'])} limited-service locations ({ppe(pu['722513'])} per employee), employing {c(us['emp'])} people combined ({us['emp_per_est']:.1f} per location, Census CBP 2023; mixes full- and part-time staff and excludes tips not on W-2 payroll). Utah had {c(pt['722511']['est'])} full-service and {c(pt['722513']['est'])} limited-service locations.</li>
<li>Survival: {B4['7225']['s5_2023']:.0%} of restaurant firms (NAICS 7225) founded in 2018 were still operating in 2023, matching the {BD['us']['s5_2023']:.0%} rate for all employer firms (Census BDS, our calculation; see <a href="business-survival-rates-by-industry.html">survival rates by industry</a>).</li>
<li>Inference (ours): franchise buyers get a known brand and playbook, but larger debt loads plus ongoing royalties, ad-fund fees and mandatory remodels leave less margin for error. For any restaurant acquisition, verify lease assignability and remaining term, prime cost (food + labor), equipment condition, and local health and alcohol permits.</li>""",
   extra)
  return (
   f"Veterinary clinics are bigger than most small businesses (about {us['emp_per_est']:.0f} employees per location on average) and borrow more. Here's what SBA 7(a) and 504 data and Census counts show for veterinary services.",
   f"""<li>Vet loans had one of the lowest loss records of our industry deep dives (only self-storage was lower): {p(a['co_rate'])} charged off by count in FY2010-2019 vs {p(A10['co_rate'])} for all 7(a) loans.</li>
<li>They're large and long. The FY2010-2019 median term was {a['term']:.0f} months vs {A10['term']:.0f} for all 7(a). Inference (ours): terms that long are consistent with real estate being part of many of these loans; the data doesn't say what each loan financed.</li>
<li>The median FY2020+ change-of-ownership loan was {m(b['own_median'])}, and buyouts were {b['own_share']:.1%} of this industry's 7(a) loans.</li>
<li>Only {us['share_under10']:.0%} of U.S. vet clinics with employees had fewer than 10 people, and {c(us['n20plus'])} had 20 or more, so this is a staffing-heavy business compared to auto repair or dental.</li>
<li>Utah counts are small ({c(ut['est'])} establishments; {c(b['ut_n'])} 7(a) loans since FY2020). Census flags the Utah employment number as having moderate noise (flag H, 2-5%).</li>""")
for code,fn,name,one in DDS:
  r=dd(code); intro,notes,extra=(r if len(r)==3 else (r[0],r[1],""))
  page(fn,f"Buying {('an ' if one[0] in 'aeiou' else 'a ')+one}: SBA loan data and industry numbers",
   f"{name} (NAICS {nc(code)}): SBA 7(a) and 504 loan counts, sizes, acquisition loans, and charge-off rates, plus Census establishment counts for the U.S. and Utah.",
   dd_body(code,name,one,intro,notes,extra),SRC_DD+(SRC_BDS_DD if code in ("238220","561730","811192","524210","541211+541213","445310","446110","722511+722513") else []),VDATE.get(code,V2))

# ---- Cross-industry data pages (content-plan items 13-15). Data: data/cross-industry.json (made by data/analyze_cross_industry.py) ----
X=json.load(open("data/cross-industry.json")); V6="November 25, 2026"
SRC_X=[("SBA 7(a) & 504 FOIA loan-level data (files as of June 30, 2026)",FOIA),
       ("SBA 7(a)/504 FOIA data dictionary (loan status, FranchiseCode and field definitions)","https://data.sba.gov/sites/default/files/uploaded_resources/7a_504_foia_data_dictionary.xlsx"),
       ("Our analysis script and output: analyze_cross_industry.py, cross-industry.json (GitHub)","https://github.com/mattski360/small-business-buyer-guide/tree/main/data")]
DDL={cd:fn for cd,fn,_,_ in DDS}; DDL.update({x:DDL["541211+541213"] for x in ("541211","541213")}); DDL.update({x:DDL["722511+722513"] for x in ("722511","722513")})
OLD={"722110":"2007 NAICS code","722211":"2007 NAICS code"}
def nm(r):
  t=r["desc"].strip()+(f' <span class=meta>({OLD[r["naics"]]})</span>' if r["naics"] in OLD else "")
  return f'<a href="{DDL[r["naics"]]}">{t}</a>' if r["naics"] in DDL else t
XM="""<li>Loans counted: every loan in the file for that group, <strong>excluding cancelled, undisbursed ("COMMIT") and not-funded</strong> loans.</li>
<li>Charge-off rate (count) = loans with status "Charged Off" ÷ loans counted. Charge-off $ rate = total gross charge-off amount ÷ total gross approved amount.</li>
<li>SBA withholds the status of loans that are still active (shown as "EXEMPT" in the file), so a loan that hasn't charged off <em>yet</em> counts as not charged off. Groups with more withheld loans may see their rates rise.</li>"""
LB=X["leaderboard"]; LA=LB["all"]; LR=sorted(LB["rows"],key=lambda r:r["co_rate"])
lb_rows="".join(f"<tr><td class=n>{i}</td><td>{nm(r)}</td><td>{r['naics']}</td><td class=n>{c(r['n'])}</td><td class=n>{m(r['median'])}</td><td class=n>{p(r['co_rate'])}</td><td class=n>{p(r['co_dollar'])}</td><td class=n>{r['exempt_rate']:.0%}</td></tr>" for i,r in enumerate(LR,1))
below=sum(r["co_rate"]<LA["co_rate"] for r in LR); top50n=sum(r["n"] for r in LR)
lo,hi=LR[0],LR[-1]
page("sba-loan-chargeoff-leaderboard-top-50-industries.html","SBA loan charge-off leaderboard: top 50 industries (FY2010-2019)",
 "Charge-off rates for SBA 7(a) loans made in FY2010-2019 in the 50 industries with the most loans, ranked from lowest to highest, from SBA's loan-level FOIA data.",
 f"""<h1>SBA loan charge-off leaderboard: the 50 most-financed industries, ranked</h1>
<p class=meta>SBA 7(a) loans approved FY2010-2019 · data as of June 30, 2026 · {c(top50n)} loans in these 50 industries out of {c(LA['n'])} total</p>
<p>Which kinds of small businesses most often failed to repay an SBA 7(a) loan? We took every 7(a) loan approved in fiscal 2010 through 2019, kept the 50 six-digit NAICS industries with the most loans, and ranked them by the share that ended up charged off (written off as a loss). Most of these loans have now either been paid off or charged off, so this cohort gives a fairly complete picture.</p>
<p>All 7(a) loans in this cohort: <strong>{p(LA['co_rate'])}</strong> charged off by count, <strong>{p(LA['co_dollar'])}</strong> of approved dollars charged off, median loan {m(LA['median'])}. {below} of the 50 industries came in below the all-loan count rate.</p>
<h2>Ranked: lowest to highest charge-off rate</h2>
<div class=t><table><tr><th>#</th><th>Industry</th><th>NAICS</th><th>Loans</th><th>Median loan</th><th>Charged off (count)</th><th>Charged off ($ of approved)</th><th>Status withheld</th></tr>{lb_rows}</table></div>
<p class=meta>"Status withheld" is the share of loans SBA still lists as active ("EXEMPT"); their final outcome isn't public yet. Linked industries have their own deep-dive page.</p>
<h2>What it shows</h2><ul>
<li>Lowest: {lo['desc']} ({p(lo['co_rate'])}), followed by {LR[1]['desc'].lower()} ({p(LR[1]['co_rate'])}) and {LR[2]['desc'].lower()} ({p(LR[2]['co_rate'])}). Highest: {hi['desc'].lower()} ({p(hi['co_rate'])}), then {LR[-2]['desc'].lower()} ({p(LR[-2]['co_rate'])}) and {LR[-3]['desc'].lower()} ({p(LR[-3]['co_rate'])}).</li>
<li>Our read (inference, not something the data proves): the low end is crowded with licensed professional practices (vets, dentists, physicians) and real-estate-heavy businesses (hotels, gas stations, child care centers), where loans tend to be larger and backed by property or a licensed owner. The high end is mostly lower-barrier businesses: residential remodelers and home builders, gyms, janitorial services, grocery and sporting-goods retail, drycleaners and restaurants.</li>
<li>Count and dollar rates can rank differently. Remodelers and other small-loan trades lose a larger share of dollars; hotels and gas stations have big loans but rarely default.</li>
<li>This covers every use of loan proceeds (startups, expansions, real estate, refinancing and acquisitions), not just business purchases, and it reflects 2010s economic conditions.</li></ul>
<h2>Caveats</h2><ul>
<li>NAICS codes in the file follow the version in use when each loan was made. Full-service and limited-service restaurants appear under both the older 2007 codes (722110, 722211) and the newer ones (722511, 722513), so restaurants show up twice. We did not merge them.</li>
<li>{c(LB['blank_naics'])} loans in the cohort had no NAICS code and are left out.</li>
<li>Industries with more withheld (still-active) loans, such as hotels ({next(r for r in LR if r['naics']=='721110')['exempt_rate']:.0%} withheld), have more outcomes still pending than industries whose loans have mostly closed out.</li></ul>
<h2>How we calculated this</h2><ul><li>Source: SBA 7(a) FOIA file for FY2010-FY2019, data as of June 30, 2026.</li><li>Top 50 = the 50 NAICS codes with the most counted loans; industry names are SBA's NaicsDescription field.</li>{XM}</ul>
<p>Related: <a href="sba-loan-chargeoff-rates-by-industry.html">charge-off rates for selected industries</a> · <a href="franchise-vs-independent-sba-loan-outcomes.html">franchise vs. independent</a> · <a href="sba-504-loans-by-industry.html">SBA 504 loans by industry</a></p>
{aff("sba-lender-marketplace")}""",SRC_X,V6)

F=X["franchise"]; f1,n1,f2,n2=F["fy10_19"]["fr"],F["fy10_19"]["non"],F["fy20p"]["fr"],F["fy20p"]["non"]
of1,on1,of2,on2=F["fy10_19"]["own_fr"],F["fy10_19"]["own_non"],F["fy20p"]["own_fr"],F["fy20p"]["own_non"]
def frow(lab,a,b,fmt,key): return f"<tr><td>{lab}</td><td class=n>{fmt(a[key])}</td><td class=n>{fmt(b[key])}</td></tr>"
def ftab(a,b,sofar=""):
  return ("<div class=t><table><tr><th>Measure</th><th>Franchise</th><th>Independent (no franchise code)</th></tr>"+frow("Loans",a,b,c,"n")+frow("Median loan",a,b,m,"median")+
   frow("Median term",a,b,lambda x:f"{x:.0f} mo","term")+frow("Charged off (count)"+sofar,a,b,p,"co_rate")+frow("Charged off ($ of approved)"+sofar,a,b,p,"co_dollar")+
   frow("Status withheld (still active)",a,b,lambda x:f"{x:.0%}","exempt_rate")+"</table></div>")
FI=F["by_industry_fy10_19"]
fi_rows="".join(f"<tr><td>{nm(d)}</td><td class=n>{c(d['fr']['n'])} ({d['fr_share']:.0%})</td><td class=n>{p(d['fr']['co_rate'])}</td><td class=n>{p(d['non']['co_rate'])}</td><td class=n>{m(d['fr']['median'])}</td><td class=n>{m(d['non']['median'])}</td></tr>" for d in FI)
fw=sum(d['fr']['co_rate']<d['non']['co_rate'] for d in FI)
page("franchise-vs-independent-sba-loan-outcomes.html","Franchise vs. independent businesses: SBA loan outcomes compared",
 "Do franchise businesses repay SBA 7(a) loans more often than independents? Charge-off rates, loan sizes and acquisition loans compared, overall and within the same industry, from SBA FOIA data.",
 f"""<h1>Franchise or independent? What SBA loan outcomes show</h1>
<p class=meta>SBA 7(a) loans · FY2010-2019 and FY2020 to June 2026 · data as of June 30, 2026</p>
<p>Franchises are often pitched as the safer way to own a business. SBA's loan-level data lets us check one piece of that: every 7(a) loan to a franchise carries a franchise code. Here's how franchise and independent borrowers compare.</p>
<h2>All 7(a) loans, FY2010-2019 (the mature cohort)</h2>{ftab(f1,n1)}
<h2>All 7(a) loans, FY2020 to June 2026</h2>{ftab(f2,n2," so far")}
<p class=meta>About three-quarters of FY2020+ loans are still active with status withheld, so those charge-off rates will rise and can't yet be compared fairly.</p>
<h2>Within the same industry (FY2010-2019)</h2>
<p>Franchises cluster in some industries (restaurants, hotels, gyms) more than others, which muddies the overall comparison. This table compares like with like: every industry with at least 300 franchise and 300 independent loans in the cohort.</p>
<div class=t><table><tr><th>Industry</th><th>Franchise loans (share of industry)</th><th>Franchise charged off</th><th>Independent charged off</th><th>Franchise median loan</th><th>Independent median loan</th></tr>{fi_rows}</table></div>
<p class=meta>Charge-off rates are by loan count. Restaurants appear under both 2007 and 2012 NAICS codes because the file uses the code in effect when each loan was made.</p>
<h2>Loans to buy an existing business</h2>
<div class=t><table><tr><th>"Change of Ownership" loans</th><th>Franchise</th><th>Independent</th></tr>
<tr><td>FY2010-2019: loans</td><td class=n>{c(of1['n'])}</td><td class=n>{c(on1['n'])}</td></tr>
<tr><td>FY2010-2019: median loan</td><td class=n>{m(of1['median'])}</td><td class=n>{m(on1['median'])}</td></tr>
<tr><td>FY2010-2019: charged off (count)</td><td class=n>{p(of1['co_rate'])}</td><td class=n>{p(on1['co_rate'])}</td></tr>
<tr><td>FY2020+: loans</td><td class=n>{c(of2['n'])}</td><td class=n>{c(on2['n'])}</td></tr>
<tr><td>FY2020+: median loan</td><td class=n>{m(of2['median'])}</td><td class=n>{m(on2['median'])}</td></tr>
<tr><td>FY2020+: charged off so far (count)</td><td class=n>{p(of2['co_rate'])}</td><td class=n>{p(on2['co_rate'])}</td></tr></table></div>
<p class=meta>The "Change of Ownership" label was used far less before FY2020, so the FY2010-2019 rows are a small, probably incomplete sample (see <a href="sba-acquisition-loans.html">acquisition loans</a>).</p>
<h2>What it shows</h2><ul>
<li>Across all FY2010-2019 7(a) loans, franchise loans were charged off <em>more</em> often by count ({p(f1['co_rate'])} vs {p(n1['co_rate'])}), and the dollar loss rates were close ({p(f1['co_dollar'])} vs {p(n1['co_dollar'])}). The data doesn't show franchises as safer overall.</li>
<li>Within the same industry the picture is mixed: franchises had the lower charge-off rate in {fw} of {len(FI)} industries. They did better in gas stations, child care, hardware stores and barber shops, and worse in full-service restaurants (2012 code), snack bars, auto repair and janitorial.</li>
<li>Franchise loans were much larger: median {m(f1['median'])} vs {m(n1['median'])} in FY2010-2019. Our inference: that likely reflects franchise borrowers financing build-out, equipment and franchise fees together, though the data doesn't show what each loan paid for.</li>
<li>For business purchases, franchise and independent acquisition loans had similar charge-off rates in FY2010-2019 ({p(of1['co_rate'])} vs {p(on1['co_rate'])}), but that sample is small.</li>
<li>Our inference, not a finding: the industry and the deal seem to matter more than whether there's a brand on the sign. In gyms, and in restaurants under the current NAICS codes, franchises did not outperform independents (under the older 2007 restaurant codes they did somewhat better).</li></ul>
<h2>How we calculated this</h2><ul><li>Franchise = the loan's FranchiseCode field is filled in; independent = blank. We didn't break out individual brands: the same brand often appears under several codes and spellings.</li>{XM}</ul>
{aff("franchise-research-or-lender")}""",SRC_X,V6)

P=X["504"]; P1,P2=P["fy10_19"],P["fy20p"]; Pa1,Pa2=P1["all"],P2["all"]
p_rows="".join(f"<tr><td>{nm(r)}</td><td class=n>{c(r['n'])}</td><td class=n>{m(r['median'])}</td><td class=n>{m(r['proj_median'])}</td><td class=n>{p(r['co_rate'])}</td><td class=n>{p(r['co_dollar'])}</td><td class=n>{p(r['7a_co_rate'])}</td></tr>" for r in P1["rows"])
p2_rows="".join(f"<tr><td>{nm(r)}</td><td class=n>{c(r['n'])}</td><td class=n>{m(r['median'])}</td><td class=n>{m(r['proj_median'])}</td><td class=n>{r['own_share']:.1%}</td></tr>" for r in P2["rows"])
fy_rows="".join(f"<tr><td>{fy}</td><td class=n>{c(v['n'])}</td><td class=n>{m(v['median'])}</td><td class=n>{p(v['co_rate'])}</td><td class=n>{v['exempt_rate']:.0%}</td></tr>" for fy,v in P["by_fy"].items())
lower=sum(r['co_rate']<r['7a_co_rate'] for r in P1["rows"])
page("sba-504-loans-by-industry.html","SBA 504 loans by industry: sizes, project costs and outcomes",
 "Which industries use SBA 504 real-estate and equipment loans most, how big the loans and projects are, and how often they were charged off, from SBA's 504 FOIA data.",
 f"""<h1>SBA 504 loans by industry: sizes and outcomes</h1>
<p class=meta>SBA 504 loans approved FY2010 to June 2026 · data as of June 30, 2026</p>
<p>The SBA 504 program finances owner-occupied real estate and major equipment. A typical project is split three ways: a bank first mortgage, a second loan from a Certified Development Company (CDC, the SBA-backed piece), and the buyer's own cash. Buying a business that owns its building, or buying the building along with the business, is where 504 comes into play.</p>
<h2>FY2010-2019 loans: top 25 industries by count</h2>
<p>All 504 loans in this cohort: {c(Pa1['n'])} loans, median CDC loan {m(Pa1['median'])}, median CDC + bank amount {m(Pa1['proj_median'])}, <strong>{p(Pa1['co_rate'])}</strong> charged off by count ({p(Pa1['co_dollar'])} of CDC dollars). For comparison, {p(LA['co_rate'])} of all 7(a) loans from the same years were charged off.</p>
<div class=t><table><tr><th>Industry</th><th>504 loans</th><th>Median CDC loan</th><th>Median CDC + bank loan</th><th>504 charged off (count)</th><th>504 charged off ($)</th><th>7(a) charged off, same years</th></tr>{p_rows}</table></div>
<p class=meta>"CDC + bank loan" adds the CDC loan to the third-party (bank) loan amount SBA reports. The borrower's down payment isn't in the data, so the full project cost is larger.</p>
<h2>FY2020 to June 2026: top 25 industries by count</h2>
<p>All 504 loans since FY2020: {c(Pa2['n'])} loans, median CDC loan {m(Pa2['median'])}, median CDC + bank amount {m(Pa2['proj_median'])}, median term {Pa2['term']:.0f} months (FY2010-2019: {Pa1['term']:.0f}). Charge-offs so far are too few to compare ({p(Pa2['co_rate'])}).</p>
<div class=t><table><tr><th>Industry</th><th>504 loans</th><th>Median CDC loan</th><th>Median CDC + bank loan</th><th>Flagged "Change of Ownership"</th></tr>{p2_rows}</table></div>
<h2>Outcomes by approval year</h2>
<div class=t><table><tr><th>Fiscal year</th><th>504 loans</th><th>Median CDC loan</th><th>Charged off (count)</th><th>Status withheld</th></tr>{fy_rows}</table></div>
<p class=meta>Read this as a maturity effect, not a trend in loan quality: 504 loans run 20-25 years, so most loans from recent years are still active and their status is withheld.</p>
<h2>What it shows</h2><ul>
<li>504 loans were charged off far less often than 7(a) loans. Among the top 25 504 industries in FY2010-2019, the 504 rate was lower than the same industry's 7(a) rate in {lower} of 25. Dentists ({p(next(r for r in P1['rows'] if r['naics']=='621210')['co_rate'])}), self-storage, insurance agencies and engineering firms were among the lowest.</li>
<li>Our inference: 504 loans are secured by real estate or long-lived equipment and sit behind a bank first mortgage plus the owner's equity, so they should hold up better than general-purpose 7(a) loans. Long terms also mean many FY2010s loans are still active, so these rates may still rise.</li>
<li>Hotels lead on size: median CDC loan {m(next(r for r in P1['rows'] if r['naics']=='721110')['median'])} (FY2010-2019) and {m(next(r for r in P2['rows'] if r['naics']=='721110')['median'])} since FY2020.</li>
<li>Buyouts are a small slice of 504: only {Pa2['own_share']:.1%} of FY2020+ 504 loans were flagged "Change of Ownership," highest in hotels, gas stations and car washes. Most business purchases are financed with 7(a) (see <a href="sba-acquisition-loans.html">acquisition loans</a>).</li></ul>
<h2>How we calculated this</h2><ul><li>Source: SBA 504 FOIA file, FY2010 to present, data as of June 30, 2026. The 504 amount (GrossApproval) is the CDC portion only.</li>
<li>Gas stations: the newer 2022 NAICS code 457110 is merged into 447110.</li>{XM}</ul>
<p>Related: <a href="sba-loan-chargeoff-leaderboard-top-50-industries.html">7(a) charge-off leaderboard</a> · <a href="sba-loan-size-and-terms-by-industry.html">loan sizes &amp; terms</a></p>
{aff("sba-504-lender-or-cdc")}""",SRC_X,V6)
# ---- Acquisition-loan pages (content-plan items 16-18). Data: data/acquisitions.json (made by data/analyze_acquisitions.py) ----
AQ=json.load(open("data/acquisitions.json")); V7="December 2, 2026"; AO=AQ["own"]; A7=AQ["all7a"]
SRC_AQ=[("SBA 7(a) FOIA loan-level data, FY2020 to present (file as of June 30, 2026)",FOIA),
        ("SBA 7(a)/504 FOIA data dictionary (BusinessAge, BankName, ProjectState and other field definitions)","https://data.sba.gov/sites/default/files/uploaded_resources/7a_504_foia_data_dictionary.xlsx"),
        ("SBA 7(a) loan program terms (maximum loan amount $5 million)","https://www.sba.gov/funding-programs/loans/7a-loans"),
        ("Our analysis script and output: analyze_acquisitions.py, acquisitions.json (GitHub)","https://github.com/mattski360/small-business-buyer-guide/tree/main/data")]
STN={"AL":"Alabama","AK":"Alaska","AZ":"Arizona","AR":"Arkansas","CA":"California","CO":"Colorado","CT":"Connecticut","DE":"Delaware","DC":"District of Columbia","FL":"Florida","GA":"Georgia","HI":"Hawaii","ID":"Idaho","IL":"Illinois","IN":"Indiana","IA":"Iowa","KS":"Kansas","KY":"Kentucky","LA":"Louisiana","ME":"Maine","MD":"Maryland","MA":"Massachusetts","MI":"Michigan","MN":"Minnesota","MS":"Mississippi","MO":"Missouri","MT":"Montana","NE":"Nebraska","NV":"Nevada","NH":"New Hampshire","NJ":"New Jersey","NM":"New Mexico","NY":"New York","NC":"North Carolina","ND":"North Dakota","OH":"Ohio","OK":"Oklahoma","OR":"Oregon","PA":"Pennsylvania","RI":"Rhode Island","SC":"South Carolina","SD":"South Dakota","TN":"Tennessee","TX":"Texas","UT":"Utah","VT":"Vermont","VA":"Virginia","WA":"Washington","WV":"West Virginia","WI":"Wisconsin","WY":"Wyoming","PR":"Puerto Rico","VI":"U.S. Virgin Islands","GU":"Guam"}
AQM=f"""<li>Source: SBA 7(a) FOIA file covering loans approved FY2020 to present (Oct 1, 2019 to June 30, 2026). FY2026 is a partial year (through June 30).</li>
<li>"Acquisition loan" means a loan whose BusinessAge field is <strong>"Change of Ownership"</strong> (the borrower is buying an existing business). Loans used for a purchase but labeled otherwise aren't counted, so true acquisition lending is likely somewhat higher.</li>
<li>Cancelled, undisbursed ("COMMIT") and not-funded loans are excluded. Loan amount is the gross approved amount (GrossApproval), not the price of the business.</li>
<li>{c(AO['n'])} acquisition loans out of {c(A7['n'])} 7(a) loans counted ({p(AO['share_of_7a'])}).</li>"""
ST=AQ["by_state"]; US=[d for d in ST if d["state"] not in("PR","VI","GU")]
ut=next(d for d in ST if d["state"]=="UT"); urank=[d["state"] for d in ST].index("UT")+1
hi_share=sorted([d for d in US if d["n"]>=100],key=lambda d:-d["share_of_7a"]); hi_med=sorted([d for d in US if d["n"]>=100],key=lambda d:-d["median"])
HL=' style="background:#fff8e1"'
st_rows="".join(f"<tr{HL if d['state']=='UT' else ''}><td class=n>{i}</td><td>{STN.get(d['state'],d['state'])}</td><td class=n>{c(d['n'])}</td><td class=n>{m(d['median'])}</td><td class=n>{m(d['mean'])}</td><td class=n>{m(d['total']/1e6)}M</td><td class=n>{p(d['share_of_7a'])}</td></tr>" for i,d in enumerate(ST,1))
fy_rows="".join(f"<tr><td>FY{fy}{' (Oct-Jun, partial)' if fy=='2026' else ''}</td><td class=n>{c(v['n'])}</td><td class=n>{m(v['median'])}</td><td class=n>{p(v['share_of_7a'])}</td></tr>" for fy,v in AQ["by_fy"].items())
page("sba-business-acquisition-loans-by-state.html","SBA business acquisition loans by state: counts and median loan size",
 "How many SBA 7(a) change-of-ownership (business purchase) loans each state got since FY2020, the median and average loan size, and acquisition share of 7(a) lending.",
 f"""<h1>SBA business acquisition loans by state</h1>
<p class=meta>SBA 7(a) loans flagged "Change of Ownership" · approved FY2020 to June 30, 2026 · {c(AO['n'])} loans, {m(AO['total']/1e9)} billion</p>
<p>Where are people buying small businesses with SBA money, and how big are those loans? We counted every SBA 7(a) loan since FY2020 where the borrower was buying an existing business, grouped by the state where the business (project) is located.</p>
<p>Nationally the median acquisition loan was <strong>{m(AO['median'])}</strong> (average {m(AO['mean'])}), and acquisitions were <strong>{p(AO['share_of_7a'])}</strong> of all 7(a) loans.</p>
<h2>Utah</h2><ul><li>{c(ut['n'])} acquisition loans since FY2020, #{urank} of {len(ST)} states and territories. Median loan {m(ut['median'])}, average {m(ut['mean'])}, {m(ut['total']/1e6)} million total.</li>
<li>Acquisitions were {p(ut['share_of_7a'])} of Utah's 7(a) loans, vs {p(AO['share_of_7a'])} nationally. Utah lenders are listed on our <a href="top-sba-lenders-business-acquisition-loans.html">top acquisition lenders</a> page.</li></ul>
<h2>All states, ranked by number of acquisition loans</h2>
<div class=t><table><tr><th>#</th><th>State</th><th>Acquisition loans</th><th>Median loan</th><th>Average loan</th><th>Total approved</th><th>Share of state's 7(a) loans</th></tr>{st_rows}</table></div>
<p class=meta>Utah is highlighted. Small states have few loans, so their medians can swing a lot.</p>
<h2>Nationally, by fiscal year</h2>
<div class=t><table><tr><th>Fiscal year</th><th>Acquisition loans</th><th>Median loan</th><th>Share of 7(a) loans</th></tr>{fy_rows}</table></div>
<h2>What it shows</h2><ul>
<li>The big states lead on count: {', '.join(STN[d['state']] for d in ST[:3])} together made up {p(sum(d['n'] for d in ST[:3])/AO['n'])} of acquisition loans.</li>
<li>Highest acquisition share among states with 100+ loans: {', '.join(f"{STN[d['state']]} ({p(d['share_of_7a'])})" for d in hi_share[:3])}. Lowest: {', '.join(f"{STN[d['state']]} ({p(d['share_of_7a'])})" for d in hi_share[-3:])}.</li>
<li>Largest median acquisition loan among states with 100+ loans: {', '.join(f"{STN[d['state']]} ({m(d['median'])})" for d in hi_med[:3])}. Smallest: {', '.join(f"{STN[d['state']]} ({m(d['median'])})" for d in hi_med[-3:])}.</li>
<li>Our inference: state medians largely reflect the industry mix (a state with lots of hotel and gas-station purchases will have bigger loans) rather than local price levels alone. See <a href="sba-acquisition-loan-size-percentiles.html">acquisition loan sizes by industry</a>.</li></ul>
<h2>How we calculated this</h2><ul>{AQM}<li>State = ProjectState (where the business is), falling back to the borrower's state if blank. Share of 7(a) loans = acquisition loans ÷ all counted 7(a) loans in that state.</li></ul>
<p>Related: <a href="sba-acquisition-loans.html">acquisition loans by industry</a> · <a href="top-sba-lenders-business-acquisition-loans.html">top acquisition lenders</a> · <a href="sba-acquisition-loan-size-percentiles.html">loan size percentiles</a></p>
{aff("sba-acquisition-lender")}""",SRC_AQ,V7)

LQ=AQ["lenders"]; LT=LQ["top"][:25]
def bk(n): return "Zions Bank (a division of Zions Bancorporation, N.A.)" if n.startswith("Zions Bank, A Division of") else n
ln_rows="".join(f"<tr><td class=n>{i}</td><td>{bk(d['bank'])}</td><td>{d['bank_state']}</td><td class=n>{c(d['n'])}</td><td class=n>{p(d['n']/AO['n'])}</td><td class=n>{m(d['median'])}</td><td class=n>{m(d['total']/1e6)}M</td><td class=n>{d['states']}</td><td class=n>{d['express_share']:.0%}</td></tr>" for i,d in enumerate(LT,1))
ul_rows="".join(f"<tr><td class=n>{i}</td><td>{bk(d['bank'])}</td><td class=n>{c(d['n'])}</td><td class=n>{m(d['median'])}</td></tr>" for i,d in enumerate(LQ["utah"],1))
lo=LT[0]
page("top-sba-lenders-business-acquisition-loans.html","Top SBA lenders for business acquisition loans (FY2020-2026)",
 "The 25 lenders that made the most SBA 7(a) change-of-ownership (business purchase) loans nationally since FY2020, plus the top 10 in Utah, from SBA FOIA data.",
 f"""<h1>Top SBA lenders for buying a business</h1>
<p class=meta>SBA 7(a) loans flagged "Change of Ownership" · approved FY2020 to June 30, 2026 · {c(AO['n'])} loans from {c(LQ['n_lenders'])} lenders</p>
<p>If you're financing a business purchase with an SBA 7(a) loan, which lenders actually do these deals? We counted every acquisition loan since FY2020 by the lender named in SBA's data.</p>
<p>Acquisition lending is concentrated but not monopolized: the top 10 lenders made <strong>{p(LQ['top10_share'])}</strong> of acquisition loans ({p(LQ['top10_dollar_share'])} of dollars) and the top 25 made {p(LQ['top25_share'])}. {lo['bank']} alone made {c(lo['n'])} ({p(lo['n']/AO['n'])}).</p>
<h2>Top 25 lenders nationally, by number of acquisition loans</h2>
<div class=t><table><tr><th>#</th><th>Lender</th><th>Lender HQ state</th><th>Acquisition loans</th><th>Share of all</th><th>Median loan</th><th>Total approved</th><th>States lent in</th><th>SBA Express share</th></tr>{ln_rows}</table></div>
<p class=meta>"Lender HQ state" is the lender address in SBA's file. "States lent in" counts distinct project states. "SBA Express share" is the share of the lender's acquisition loans made under the faster, smaller SBA Express process.</p>
<h2>Top 10 lenders for acquisition loans in Utah</h2>
<div class=t><table><tr><th>#</th><th>Lender</th><th>Utah acquisition loans</th><th>Median loan</th></tr>{ul_rows}</table></div>
<p class=meta>{c(ut['n'])} Utah acquisition loans from {LQ['utah_n_lenders']} lenders since FY2020.</p>
<h2>What it shows</h2><ul>
<li>National SBA specialists that lend across many states (for example {lo['bank']}, {LT[2]['bank']} and {LT[3]['bank']}) sit alongside regional banks that mostly lend near home.</li>
<li>Median loan size varies a lot by lender, from {m(min(d['median'] for d in LT))} to {m(max(d['median'] for d in LT))} among the top 25. Our inference: that reflects each lender's niche (for example, hotel or gas-station buyouts vs. smaller service businesses), so a lender's typical deal size is worth asking about up front.</li>
<li>In Utah, local and regional banks (Zions, Central Bank, State Bank of Southern Utah) show up next to national SBA lenders, and the national lenders' Utah median loans tend to be larger.</li>
<li>This page shows volume only. It doesn't rank lenders on rates, fees, speed or service, and a lender's loan count isn't a recommendation.</li></ul>
<h2>How we calculated this</h2><ul>{AQM}<li>Lenders are grouped by BankName exactly as written in SBA's file. Banks that merged or renamed during the period may appear under more than one name, and the counts reflect the lender of record at approval.</li></ul>
<p>Related: <a href="sba-business-acquisition-loans-by-state.html">acquisition loans by state</a> · <a href="sba-acquisition-loan-size-percentiles.html">loan size percentiles</a> · <a href="sba-acquisition-loans.html">acquisition loans by industry</a></p>
{aff("sba-acquisition-lender")}""",SRC_AQ,V7)

QL=[("0.05","5th"),("0.1","10th"),("0.25","25th"),("0.5","Median"),("0.75","75th"),("0.9","90th"),("0.95","95th"),("0.99","99th")]
qcells=lambda d:"".join(f"<td class=n>{m(d[q])}</td>" for q,_ in QL)
qhead="".join(f"<th>{l}</th>" for _,l in QL)
P=AQ["pct"]
fyq="".join(f"<tr><td>FY{fy}{' (partial)' if fy=='2026' else ''}</td>{qcells(v)}</tr>" for fy,v in AQ["pct_by_fy"].items())
ALI={"445310":"merged with 2022 code 445320","447110":"merged with 2022 code 457110"}
def nqn(d):
  t=d["desc"]; t=f'<a href="{DDL[d["naics"]]}">{t}</a>' if d["naics"] in DDL else t
  return t+(f' <span class=meta>({ALI[d["naics"]]})</span>' if d["naics"] in ALI else "")
nq="".join(f"<tr><td>{nqn(d)}</td><td class=n>{c(d['n'])}</td><td class=n>{m(d['0.25'])}</td><td class=n>{m(d['0.5'])}</td><td class=n>{m(d['0.75'])}</td><td class=n>{m(d['0.9'])}</td></tr>" for d in AQ["pct_by_naics"])
def blab(b): return f"Under {m(b['hi'])}" if b['lo']==0 else ("Exactly $5,000,000 (program max)" if b['lo']==5000000 else f"{m(b['lo'])} to {m(b['hi']-1)}")
bq="".join(f"<tr><td>{blab(b)}</td><td class=n>{c(b['n'])}</td><td class=n>{p(b['n']/AO['n'])}</td></tr>" for b in AQ["buckets"] if b['n'])
FR=AQ["pct_franchise"]; EX=AQ["pct_express"]
page("sba-acquisition-loan-size-percentiles.html","How big are SBA loans to buy a business? Loan size percentiles (FY2020-2026)",
 "Percentiles of SBA 7(a) change-of-ownership (business purchase) loan sizes since FY2020: 10th to 99th percentile, by year, by size band and by industry, from SBA FOIA data.",
 f"""<h1>How big are SBA loans to buy a business?</h1>
<p class=meta>SBA 7(a) loans flagged "Change of Ownership" · approved FY2020 to June 30, 2026 · {c(AO['n'])} loans</p>
<p>The median tells you the middle deal, but buyers usually want to know the range: what does a small acquisition loan look like, and how big is a big one? Here is the full distribution of SBA 7(a) loan sizes for business purchases since FY2020.</p>
<p>Half of acquisition loans were between <strong>{m(P['0.25'])}</strong> and <strong>{m(P['0.75'])}</strong>. The median was {m(P['0.5'])}, one in ten was under {m(P['0.1'])}, and one in ten was over {m(P['0.9'])}.</p>
<h2>Percentiles, all acquisition loans</h2>
<div class=t><table><tr><th>Group</th>{qhead}</tr><tr><td>All ({c(AO['n'])})</td>{qcells(P)}</tr>
<tr><td>Franchise ({c(FR['fr_n'])})</td>{qcells(FR['fr'])}</tr><tr><td>Independent ({c(AO['n']-FR['fr_n'])})</td>{qcells(FR['non'])}</tr>
<tr><td>SBA Express only ({c(EX['n_express'])})</td>{qcells(EX['express'])}</tr></table></div>
<p class=meta>Read the "25th" column as "25% of loans were this size or smaller." SBA Express loans are capped at $500,000, which is why that row tops out low.</p>
<h2>By fiscal year</h2>
<div class=t><table><tr><th>Fiscal year</th>{qhead}</tr>{fyq}</table></div>
<h2>By loan size band</h2>
<div class=t><table><tr><th>Loan size</th><th>Loans</th><th>Share</th></tr>{bq}</table></div>
<p class=meta>The 7(a) maximum is $5 million, so {c(AQ['at_5m'])} loans ({p(AQ['at_5m']/AO['n'])}) sit exactly at the cap.</p>
<h2>By industry (20 industries with the most acquisition loans)</h2>
<div class=t><table><tr><th>Industry</th><th>Loans</th><th>25th pct</th><th>Median</th><th>75th pct</th><th>90th pct</th></tr>{nq}</table></div>
<h2>What it shows</h2><ul>
<li>Acquisition loans are big compared with 7(a) lending overall: the median acquisition loan ({m(P['0.5'])}) is {AO['median']/A7['median']:.1f}x the median for all 7(a) loans ({m(A7['median'])}).</li>
<li>Sizes have crept up. The FY2026 (partial year) median is {m(AQ['pct_by_fy']['2026']['0.5'])}, vs {m(AQ['pct_by_fy']['2020']['0.5'])} in FY2020. These are nominal dollars, not adjusted for inflation.</li>
<li>Franchise purchases skew larger (median {m(FR['fr']['0.5'])} vs {m(FR['non']['0.5'])} for independents).</li>
<li>Our inference: the loan isn't the purchase price. Buyers also put in their own equity, and some deals add seller financing, so the price of a typical financed business is likely higher than these loan amounts. The loan amount can also include working capital or real estate.</li></ul>
<h2>How we calculated this</h2><ul>{AQM}<li>Percentiles use linear interpolation between loans. NAICS 2022 codes for liquor stores (445320) and gas stations (457110) are merged into their older equivalents.</li></ul>
<p>Related: <a href="sba-acquisition-loans.html">acquisition loans by industry</a> · <a href="sba-business-acquisition-loans-by-state.html">by state</a> · <a href="top-sba-lenders-business-acquisition-loans.html">top lenders</a> · <a href="what-small-businesses-sell-for.html">what small businesses sell for</a></p>
{aff("sba-acquisition-lender")}""",SRC_AQ,V7)
# ---- Census BDS survival page (content-plan item 20). Data: data/bds-survival.json (made by data/analyze_bds.py) ----
SRC_BDS=[("U.S. Census Bureau, Business Dynamics Statistics (BDS) 2023 datasets",BDSU),
         ("BDS 2023 CSV tables used: bds2023_fa, bds2023_sec, bds2023_sec_fa, bds2023_st_fa, bds2023_vcn4_fa","https://www2.census.gov/programs-surveys/bds/tables/time-series/2023/"),
         ("BDS codebook and glossary (firm age, firm death and exit-rate definitions)","https://www.census.gov/content/dam/Census/programs-surveys/business-dynamics-statistics/codebook-glossary.pdf"),
         ("BDS methodology","https://www.census.gov/programs-surveys/bds/documentation/methodology.html"),
         ("Our analysis script and output: analyze_bds.py, bds-survival.json (GitHub)","https://github.com/mattski360/small-business-buyer-guide/tree/main/data")]
BU=BD["us"]; BS=sorted(BD["sectors"],key=lambda r:-r["s5_2023"]); BN=sorted(BD["naics4"],key=lambda r:-r["s5_2023"])
DDL4={"2381":["238160"],"2382":["238210","238220"],"4471":["447110"],"5311":["531130"],"5419":["541940"],"5617":["561710","561720","561730"],"6212":["621210"],"6244":["624410"],"7139":["713940"],"7211":["721110"],"8111":["811111","811192"],"5242":["524210"],"5412":["541211+541213"]}
DDN={cd:(fn,nm) for cd,fn,nm,_ in DDS}
dl4=lambda k:", ".join(f'<a href="{DDN[x][0]}">{DDN[x][1]}</a>' for x in DDL4.get(k,[])) or "—"
AGEL={"b) 1":"1 year","c) 2":"2 years","d) 3":"3 years","e) 4":"4 years","f) 5":"5 years","g) 6 to 10":"6-10 years","h) 11 to 15":"11-15 years","i) 16 to 20":"16-20 years","j) 21 to 25":"21-25 years","k) 26+":"26+ years","l) Left Censored":"Founded before 1977 (exact age unknown)"}
sec_rows="".join(f"<tr><td>{r['name']}</td><td>{r['code']}</td><td class=n>{c(int(r['firms_2023']))}</td><td class=n>{r['s5_2023']:.1%}</td><td class=n>{r['s5_2018']:.1%}</td><td class=n>{r['s1_2023']:.1%}</td><td class=n>{r['firm_death_rate_2023']:.1%}</td><td class=n>{r['firm_death_rate_avg_2014_2023']:.1%}</td></tr>" for r in BS)
n4_rows="".join(f"<tr><td>{r['name']}</td><td>{r['code']}</td><td class=n>{c(int(r['births_2018']))}</td><td class=n>{r['s5_2023']:.1%}</td><td class=n>{r['s5_2018']:.1%}</td><td class=n>{r['s1_2023']:.1%}</td><td>{dl4(r['code'])}</td></tr>" for r in BN)
age_rows="".join(f"<tr><td>{AGEL[k]}</td><td class=n>{v:.1f}%</td></tr>" for k,v in BU["exit_by_age_2023"].items())
curve_rows="".join(f"<tr><td>{2018+n} (age {n})</td><td class=n>{v:.1%}</td></tr>" for n,v in enumerate(BU["curve_2018"]) if n)
hiS,loS=BS[0],BS[-1]; hiN,loN=BN[0],BN[-1]; above=sum(r["firm_death_rate_2023"]>r["firm_death_rate_avg_2014_2023"] for r in BS)
page("business-survival-rates-by-industry.html","Small business survival rates by industry: how many make it 5 years (Census BDS)",
 "How many U.S. employer businesses survive one and five years, by industry, plus exit rates by business age and Utah vs U.S., from the Census Bureau's Business Dynamics Statistics (2023 release).",
 f"""<h1>How many businesses survive five years? Survival and exit rates by industry</h1>
<p class=meta>Census Business Dynamics Statistics, 2023 release (data through March 2023) · {c(int(BU['firms_2023']))} U.S. employer firms in 2023</p>
<p>When you buy a business, you're betting it keeps going. The Census Bureau's Business Dynamics Statistics (BDS) track every U.S. business with paid employees from year to year, so they show how often young and established firms close, and how that differs by industry.</p>
<h2>The headline: about half of new employer businesses last five years</h2>
<p>{c(int(BU['births_2018']))} U.S. employer firms were age 0 (first year with employees) in March 2018. In March 2023, {c(int(BU['age5_2023']))} firms were age 5, which works out to <strong>{BU['s5_2023']:.1%}</strong> (our calculation). The 2013 group, measured in 2018, came in at {BU['s5_2018']:.1%}.</p>
<div class=t><table><tr><th>Year (firm age)</th><th>Firms still operating, as a share of the 2018 starts</th></tr>{curve_rows}</table></div>
<h2>Five-year survival by sector</h2>
<div class=t><table><tr><th>Sector</th><th>NAICS</th><th>Firms, 2023</th><th>5-year survival (2018 starts, measured 2023)</th><th>5-year survival (2013 starts, measured 2018)</th><th>1-year survival (2022 starts)</th><th>Firm death rate, year to Mar 2023</th><th>Firm death rate, 2014-2023 avg</th></tr>{sec_rows}</table></div>
<p class=meta>Survival = firms of age N in the later year ÷ firms of age 0 N years earlier. Firm death rate = firms that closed entirely during the year ÷ firms in the prior March. Both are our calculations from published BDS counts.</p>
<h2>Selected industries buyers look at (4-digit NAICS)</h2>
<div class=t><table><tr><th>Industry</th><th>NAICS</th><th>Firms started, 2018</th><th>5-year survival (2018 starts)</th><th>5-year survival (2013 starts)</th><th>1-year survival (2022 starts)</th><th>Our SBA loan deep dives</th></tr>{n4_rows}</table></div>
<p class=meta>4-digit groups are broader than our 6-digit deep dives. For example, "services to buildings" includes janitorial, pest control and landscaping together. BDS uses vintage-consistent 2017 NAICS codes.</p>
<h2>Older businesses close less often</h2>
<p>Share of establishments that closed in the year to March 2023, by the age of the firm that owned them (all sectors, rates published by Census):</p>
<div class=t><table><tr><th>Firm age</th><th>Establishment exit rate</th></tr>{age_rows}</table></div>
<h2>Utah</h2>
<p>Utah's 2018 starts had a five-year survival rate of {BD['ut']['s5_2023']:.1%} (U.S.: {BU['s5_2023']:.1%}), which ranked {BD['ut_rank_s5_2023']}th of {BD['n_states']} (50 states plus DC, highest first). One-year survival for Utah's 2022 starts was {BD['ut']['s1_2023']:.1%} (U.S.: {BU['s1_2023']:.1%}). In state tables a firm with locations in several states is counted in each, so state figures aren't strictly comparable to the national one.</p>
<h2>What it shows</h2><ul>
<li>Across all industries, {1-BU['curve_2018'][1]:.0%} of 2018 starts were gone after one year and about {1-BU['s5_2023']:.0%} after five. The biggest drop comes in year one.</li>
<li>By sector, five-year survival ran from {loS['s5_2023']:.1%} ({loS['name'].lower()}) to {hiS['s5_2023']:.1%} ({hiS['name'].lower()}) for the 2018 starts.</li>
<li>Among the industries in our second table, {hiN['name'].lower()} had the highest five-year survival ({hiN['s5_2023']:.1%}) and {loN['name'].lower()} the lowest ({loN['s5_2023']:.1%}). Restaurants came in at {B4['7225']['s5_2023']:.1%}, about the all-firm rate.</li>
<li>Exit rates fall with age: {BU['exit_by_age_2023']['b) 1']:.1f}% of establishments owned by one-year-old firms closed in the year to March 2023, vs {BU['exit_by_age_2023']['k) 26+']:.1f}% for firms 26 years or older. Inference (ours): buying an established business skips the riskiest early years, but even mature firms close at a steady rate, so age alone doesn't make a deal safe.</li>
<li>Closures ticked up recently: the firm death rate in the year to March 2023 was above its 2014-2023 average in {above} of {len(BS)} sectors. The data doesn't say why.</li>
<li>A sale isn't a closure. Census doesn't count a firm as dead when it ends because of a merger or acquisition, and a business that keeps its establishments keeps its age after an ownership change.</li></ul>
<h2>How we calculated this</h2><ul><li>Source: Census BDS 2023 release CSV tables (national by firm age, by sector, sector by firm age, state by firm age, and 4-digit industry by firm age). Each year's counts are as of the pay period including March 12.</li>
<li>Covers employer businesses only (firms with paid employees). Owner-only businesses aren't included.</li>
<li>Firm age is based on employment: a firm is age 0 in the first year any of its establishments has employees, and a new firm made from existing establishments takes the age of the oldest one (BDS codebook).</li>
<li>Our survival ratio compares counts, not the same tracked firms. Firms formed from existing establishments can show up at age 5 without having been counted at age 0, so treat these as close estimates, not exact cohort survival rates.</li>
<li>Firm deaths count only firms whose establishments all closed. Sectors are 2017 NAICS. "Management of companies" (55) is mostly holding companies and isn't useful for most buyers.</li></ul>
<p>Related: <a href="sba-loan-chargeoff-leaderboard-top-50-industries.html">SBA loan charge-off leaderboard</a> · <a href="sba-loan-chargeoff-rates-by-industry.html">charge-off rates by industry</a> · <a href="evaluate-a-business-checklist.html">evaluation checklist</a></p>
{aff("diligence-or-qoe-service")}""",SRC_BDS,V8)
XS=[("sba-loan-chargeoff-leaderboard-top-50-industries.html","SBA loan charge-off leaderboard: top 50 industries"),("franchise-vs-independent-sba-loan-outcomes.html","Franchise vs. independent: SBA loan outcomes"),("sba-504-loans-by-industry.html","SBA 504 loans by industry"),("sba-business-acquisition-loans-by-state.html","SBA business acquisition loans by state"),("top-sba-lenders-business-acquisition-loans.html","Top SBA lenders for business acquisition loans"),("sba-acquisition-loan-size-percentiles.html","SBA acquisition loan size percentiles"),("business-survival-rates-by-industry.html","Business survival rates by industry (Census BDS)")]

page("index.html","Data-driven guides for buying a small business","Independent, data-first guides for small-business buyers: industry outcomes, sale multiples, and how deals get financed.",
 f"""<h1>Buying a small business? Start with the data.</h1>
<p>Plain, sourced numbers for buyers: which industries hold up, what businesses sell for, and how deals actually get financed. Every number links to its public source.</p>
<ul><li><a href="evaluate-a-business-checklist.html">How to evaluate a small business for sale (checklist)</a></li>
<li><a href="sba-loan-chargeoff-rates-by-industry.html">SBA loan charge-off rates by industry</a>: laundromats {p(r10['812310']['co_rate'])}, car washes {p(r10['811192']['co_rate'])}, all loans {p(r10['ALL']['co_rate'])} (FY2010-2019)</li>
<li><a href="sba-acquisition-loans.html">SBA loans used to buy a business</a>: {c(r20['ALL']['own']['n'])} since FY2020, median {m(r20['ALL']['own']['median'])}</li>
<li><a href="sba-loan-size-and-terms-by-industry.html">Loan sizes, terms and rates by industry</a></li>
<li><a href="what-small-businesses-sell-for.html">What small businesses sell for (Q3 2026)</a></li></ul>
<h2>Industry deep dives</h2><ul>"""+"".join(f'<li><a href="{fn}">{nm}</a>: median FY2020+ acquisition loan {m(D[cd]["7a_fy20p"]["own_median"])}, FY2010-2019 charge-off rate {p(D[cd]["7a_fy10_19"]["co_rate"])}</li>' for cd,fn,nm,_ in DDS)+"""</ul><h2>Cross-industry data</h2><ul>"""+"".join(f'<li><a href="{h}">{t}</a></li>' for h,t in XS)+"""</ul>""",
 [("SBA 7(a) FOIA data",FOIA),("BizBuySell Insight Report",BBS),("Census County Business Patterns 2023",CBP)])

page("disclaimer.html","Disclaimer","Disclaimer","""<h1>Disclaimer</h1><p>Small Business Buyer Guide is an independent informational site. It is not affiliated with or endorsed by the U.S. Small Business Administration, any lender, broker, or marketplace.</p>
<p>Nothing here is financial, investment, legal, or tax advice. Historical loan statistics describe past loans and don't predict any individual business or deal. Do your own due diligence and consult qualified professionals.</p>
<p>We compute figures from public data and publish our method and code. If you find an error, the original source wins.</p>""")
page("affiliate-disclosure.html","Affiliate disclosure","Affiliate disclosure","""<h1>Affiliate disclosure</h1><p>Some pages may link to lenders, marketplaces, or services. If you use some of those links, we may earn a commission or referral fee at no extra cost to you. Such links will be labeled.</p>
<p>Compensation doesn't change our data. Every figure comes from a cited public source.</p><p class="meta">As of October 21, 2026, this site has no active affiliate relationships.</p>""")
print("built")
