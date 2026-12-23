#!/usr/bin/env python3
"""Industry deep dives: SBA 7(a) + 504 FOIA (as of 2026-06-30) and Census CBP 2023.
Run from a folder with the FOIA CSVs and cbp/cbp23us.txt, cbp/cbp23st.txt. Writes industry-deep-dives.json."""
import csv,json,statistics as st,collections as C,sys
CODES=["811111","621210","541940","561710","561720","238210","238160","624410","713940","531130","721110","447110","238220","561730","811192","524210","541211+541213","445310","446110","722511+722513"]
ALIAS={
  "457110":"447110",  # 2022 NAICS gas stations w/ convenience stores -> 2017 code used by CBP 2023
  "445320":"445310",  # 2022 NAICS beer, wine, and liquor retailers -> 2017 code used by CBP 2023
  "456110":"446110",  # 2022 NAICS pharmacies and drug retailers -> 2017 code used by CBP 2023
}
GROUPS={
  "541211+541213":["541211","541213"],  # merged deep dives: CPA offices + other accounting services (incl. tax prep)
  "722511+722513":["722511","722513"],  # merged deep dives: full-service + limited-service restaurants
}
for g,ms in GROUPS.items():
  for x in ms: ALIAS[x]=g
med=lambda a:st.median(a) if a else None
def s7(R):
  n=len(R)
  if not n: return {"n":0}
  ga=sum(x["amt"] for x in R)
  own=[x for x in R if "Change of Ownership" in x["age"]]
  return {"n":n,"median":med([x["amt"] for x in R]),"total":ga,
    "co_rate":sum(x["s"]=="CHGOFF" for x in R)/n,"co_dollar":sum(x["co"] for x in R)/ga if ga else None,
    "pif_rate":sum(x["s"]=="PIF" for x in R)/n,
    "term":med([x["term"] for x in R if x["term"]]),"rate":med([x["rate"] for x in R if x.get("rate")]),
    "fixed_share":sum(x.get("fv")=="F" for x in R)/n,
    "franchise_share":sum(bool(x["fr"]) for x in R)/n,
    "own_n":len(own),"own_share":len(own)/n,"own_median":med([x["amt"] for x in own]),
    "own_co_rate":(sum(x["s"]=="CHGOFF" for x in own)/len(own)) if own else None,
    "own_term":med([x["term"] for x in own if x["term"]]),
    "ut_n":sum(x["st"]=="UT" for x in R),"ut_median":med([x["amt"] for x in R if x["st"]=="UT"]),
    "ages":dict(C.Counter(x["age"] for x in R).most_common(8))}
def load(fn,prog):
  out=C.defaultdict(list)
  for r in csv.DictReader(open(fn,newline='',encoding='latin-1')):
    raw_c=r["NaicsCode"].strip(); c=ALIAS.get(raw_c,raw_c); s=r["LoanStatus"].strip().replace(" ","")
    if s in("CANCLD","COMMIT","NOTFUNDED"): continue
    if c not in CODES and prog=="7a": continue
    x={"s":s,"amt":float(r["GrossApproval"] or 0),"co":float(r["GrossChargeOffAmount"] or 0),"age":r["BusinessAge"].strip(),
       "term":float(r["TermInMonths"] or 0),"fr":r["FranchiseCode"].strip()!="","st":r["ProjectState"].strip(),"fy":int(r["ApprovalFY"]),"raw_c":raw_c}
    if prog=="7a": x["rate"]=float(r["InitialInterestRate"] or 0); x["fv"]=r["FixedorVariableInterestInd"].strip()
    out[c].append(x)
    if prog=="504": out["ALL"].append(x)
  return out
res={c:{} for c in CODES}
for fn,key in [("FOIA_7a_FY2010_FY2019_asof_260630.csv","7a_fy10_19"),("FOIA_7a_FY2020_Present_asof_260630.csv","7a_fy20p")]:
  L=load(fn,"7a")
  for c in CODES: res[c][key]=s7(L[c])
  # Restaurant sub-splits: full-service (722511) vs limited-service (722513) and franchise vs independent
  rr=L["722511+722513"]
  res["722511+722513"][key+"_split"]={
    "franchise":s7([x for x in rr if x["fr"]]),
    "independent":s7([x for x in rr if not x["fr"]]),
    "722511":s7([x for x in rr if x["raw_c"]=="722511"]),
    "722513":s7([x for x in rr if x["raw_c"]=="722513"]),
    "722511_fr":s7([x for x in rr if x["raw_c"]=="722511" and x["fr"]]),
    "722511_ind":s7([x for x in rr if x["raw_c"]=="722511" and not x["fr"]]),
    "722513_fr":s7([x for x in rr if x["raw_c"]=="722513" and x["fr"]]),
    "722513_ind":s7([x for x in rr if x["raw_c"]=="722513" and not x["fr"]]),
  }
L=load("FOIA_504_FY2010_Present_asof_260630.csv","504")
res["ALL504"]={"504_fy10_19":s7([x for x in L["ALL"] if x["fy"]<=2019]),"504_fy20p":s7([x for x in L["ALL"] if x["fy"]>=2020])}
for c in CODES:
  res[c]["504_fy10_19"]=s7([x for x in L[c] if x["fy"]<=2019]); res[c]["504_fy20p"]=s7([x for x in L[c] if x["fy"]>=2020])
def cbp(fn,geo):
  want={m:g for g,ms in GROUPS.items() for m in ms}; acc=C.defaultdict(list)
  for r in csv.DictReader(open(fn)):
    if (r["naics"] in CODES or r["naics"] in want) and r["lfo"]=="-" and (r.get("fipstate")==geo or r.get("uscode")==geo):
      acc[want.get(r["naics"],r["naics"])].append(r)
  for k,rs in acc.items():
    S=lambda f:sum(int(r[f]) for r in rs)
    est,emp,ap=S("est"),S("emp"),S("ap"); sm=S("n<5")+S("n5_9")
    v={"est":est,"emp":emp,"emp_flag":"/".join(r["emp_nf"] for r in rs),"payroll_k":ap,
        "pay_per_emp":ap*1000/emp if emp else None,"emp_per_est":emp/est,"share_under10":sm/est,
        "share_under5":S("n<5")/est,"n20plus":est-sm-S("n10_19")}
    if len(rs)>1: v["parts"]={r["naics"]:{"est":int(r["est"]),"emp":int(r["emp"]),"emp_flag":r["emp_nf"],"payroll_k":int(r["ap"])} for r in rs}
    yield k,v
for c,v in cbp("cbp/cbp23us.txt","98"): res[c]["cbp_us"]=v
for c,v in cbp("cbp/cbp23st.txt","49"): res[c]["cbp_ut"]=v
json.dump(res,open(sys.argv[1] if len(sys.argv)>1 else "industry-deep-dives.json","w"),indent=1)
