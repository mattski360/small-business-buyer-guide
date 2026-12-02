#!/usr/bin/env python3
"""Acquisition-loan pages (content-plan items 16-18): SBA 7(a) FOIA FY2020-present file (as of 2026-06-30).
'Acquisition loan' = BusinessAge 'Change of Ownership' (flag appears in the FOIA data from FY2018 on).
Run from the folder holding the FOIA CSVs. Writes acquisitions.json (or path in argv[1])."""
import csv,json,statistics as st,collections as C,sys
ALIAS={"457110":"447110","445320":"445310"}  # 2022 NAICS codes merged into their 2017 equivalents
def pct(a,q):
  a=sorted(a); k=(len(a)-1)*q; f=int(k); return a[f]+(a[min(f+1,len(a)-1)]-a[f])*(k-f)
Q=[.05,.10,.25,.50,.75,.90,.95,.99]
def stats(R,allR=None):
  a=[x["amt"] for x in R]; n=len(R)
  d={"n":n,"total":sum(a),"median":st.median(a),"mean":sum(a)/n,"co_n":sum(x["s"]=="CHGOFF" for x in R),
     "express_share":sum("Express" in x["pm"] for x in R)/n,"term":st.median([x["term"] for x in R if x["term"]] or [0]),
     "rate":st.median([x["rate"] for x in R if x["rate"]] or [0])}
  if allR is not None: d["share_of_7a"]=n/len(allR) if allR else None
  return d
rows=[]
for r in csv.DictReader(open("FOIA_7a_FY2020_Present_asof_260630.csv",newline='',encoding='latin-1')):
  s=r["LoanStatus"].strip().replace(" ","")
  if s in("CANCLD","COMMIT","NOTFUNDED"): continue
  rows.append({"s":s,"own":"Change of Ownership" in r["BusinessAge"],"amt":float(r["GrossApproval"] or 0),"st":r["ProjectState"].strip() or r["BorrState"].strip(),
    "bank":r["BankName"].strip(),"fdic":r["BankFDICNumber"].strip(),"bst":r["BankState"].strip(),"fy":int(r["ApprovalFY"]),"pm":r["ProcessingMethod"],
    "term":float(r["TermInMonths"] or 0),"rate":float(r["InitialInterestRate"] or 0),"naics":ALIAS.get(r["NaicsCode"].strip(),r["NaicsCode"].strip()),"nd":r["NaicsDescription"].strip(),
    "fr":r["FranchiseCode"].strip()!=""})
O=[x for x in rows if x["own"]]; out={"all7a":stats(rows),"own":stats(O,rows),"fy_range":[min(x["fy"] for x in O),max(x["fy"] for x in O)]}
# 16: by state
g=C.defaultdict(list); ga=C.Counter()
for x in rows: ga[x["st"]]+=1
for x in O: g[x["st"]].append(x)
out["by_state"]=sorted([dict(state=k,**stats(v),share_of_7a=len(v)/ga[k]) for k,v in g.items() if k],key=lambda d:-d["n"])
out["by_fy"]={fy:stats([x for x in O if x["fy"]==fy],[x for x in rows if x["fy"]==fy]) for fy in sorted({x["fy"] for x in O})}
# 17: lenders (grouped by BankName as written in the file)
L=C.defaultdict(list)
for x in O: L[x["bank"]].append(x)
lt=sorted(L,key=lambda k:-len(L[k]))
out["lenders"]={"n_lenders":len(L),"top":[dict(bank=k,bank_state=C.Counter(x["bst"] for x in L[k]).most_common(1)[0][0],
   states=len({x["st"] for x in L[k]}),**stats(L[k])) for k in lt[:30]],
   "top10_share":sum(len(L[k]) for k in lt[:10])/len(O),"top25_share":sum(len(L[k]) for k in lt[:25])/len(O),
   "top10_dollar_share":sum(sum(x["amt"] for x in L[k]) for k in lt[:10])/out["own"]["total"]}
U=[x for x in O if x["st"]=="UT"]; UL=C.defaultdict(list)
for x in U: UL[x["bank"]].append(x)
out["lenders"]["utah"]=[dict(bank=k,**stats(v)) for k,v in sorted(UL.items(),key=lambda kv:-len(kv[1]))[:10]]
out["lenders"]["utah_n_lenders"]=len(UL)
# 18: size distribution
a=[x["amt"] for x in O]; out["pct"]={str(q):pct(a,q) for q in Q}
out["pct_by_fy"]={fy:{str(q):pct([x["amt"] for x in O if x["fy"]==fy],q) for q in Q} for fy in sorted({x["fy"] for x in O})}
B=[(0,150000),(150000,350000),(350000,500000),(500000,1000000),(1000000,2000000),(2000000,3000000),(3000000,5000000),(5000000,5000001),(5000001,1e12)]
out["buckets"]=[{"lo":lo,"hi":hi,"n":sum(lo<=v<hi for v in a)} for lo,hi in B]
out["at_5m"]=sum(v==5000000 for v in a)
N=C.defaultdict(list); nd=C.defaultdict(C.Counter)
for x in O: N[x["naics"]].append(x["amt"]); nd[x["naics"]][x["nd"]]+=1
out["pct_by_naics"]=[{"naics":k,"desc":nd[k].most_common(1)[0][0],"n":len(N[k]),**{str(q):pct(N[k],q) for q in Q}} for k in sorted([k for k in N if k],key=lambda k:-len(N[k]))[:20]]
out["pct_franchise"]={"fr":{str(q):pct([x["amt"] for x in O if x["fr"]],q) for q in Q},"non":{str(q):pct([x["amt"] for x in O if not x["fr"]],q) for q in Q},
  "fr_n":sum(x["fr"] for x in O)}
out["pct_express"]={"express":{str(q):pct([x["amt"] for x in O if "Express" in x["pm"]],q) for q in Q},"n_express":sum("Express" in x["pm"] for x in O)}
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else "acquisitions.json","w"),indent=1)
print("ok",len(rows),len(O))
