#!/usr/bin/env python3
"""Census Business Dynamics Statistics (BDS, 2023 release; data years 1978-2023): business survival and exit rates by industry.
Run from a folder containing these files from https://www2.census.gov/programs-surveys/bds/tables/time-series/2023/ :
bds2023_sec.csv, bds2023_sec_fa.csv, bds2023_fa.csv, bds2023_st_fa.csv, bds2023_vcn4_fa.csv. Writes bds-survival.json.
Survival = firms of age N in year t / firms of age 0 in year t-N (a pseudo-cohort ratio, our calculation; see page caveats)."""
import csv,json,sys,collections as C
def num(v):
  try: return float(v)
  except: return None   # D/S/X/N flags (suppressed or not applicable)
def rows(fn): return list(csv.DictReader(open(fn)))
AGE={0:"a) 0",1:"b) 1",2:"c) 2",3:"d) 3",4:"e) 4",5:"f) 5"}
def surv(idx,key,t,n):
  a=idx.get((key,t,AGE[n]),{}).get("firms"); b=idx.get((key,t-n,AGE[0]),{}).get("firms")
  a,b=num(a) if a else None,num(b) if b else None
  return (a/b) if a is not None and b else None
def fa_index(fn,keycol):
  return {(r[keycol] if keycol else "US",int(r["year"]),r["fage"]):r for r in rows(fn)}
SECN={"11":"Agriculture, forestry, fishing","21":"Mining, oil and gas","22":"Utilities","23":"Construction","31-33":"Manufacturing","42":"Wholesale trade",
 "44-45":"Retail trade","48-49":"Transportation and warehousing","51":"Information","52":"Finance and insurance","53":"Real estate and rental/leasing",
 "54":"Professional, scientific and technical services","55":"Management of companies","56":"Administrative, support and waste services","61":"Educational services",
 "62":"Health care and social assistance","71":"Arts, entertainment and recreation","72":"Accommodation and food services","81":"Other services (repair, personal, laundry, etc.)"}
out={"release":"BDS 2023 (data through March 2023)"}
# all sectors, US
F=fa_index("bds2023_fa.csv",None)
def block(idx,key):
  return {"s1_2023":surv(idx,key,2023,1),"s5_2023":surv(idx,key,2023,5),"s5_2018":surv(idx,key,2018,5),"s5_2019":surv(idx,key,2019,5),
          "births_2018":num(idx.get((key,2018,AGE[0]),{}).get("firms","x")),"age5_2023":num(idx.get((key,2023,AGE[5]),{}).get("firms","x")),
          "curve_2018":[surv(idx,key,2018+n,n) for n in range(0,6)]}
out["us"]=block(F,"US")
out["us"]["exit_by_age_2023"]={r[2]:num(F[r]["estabs_exit_rate"]) for r in F if r[1]==2023 and r[2]!="a) 0"}
out["us"]["firms_2023"]=sum(num(F[r]["firms"]) for r in F if r[1]==2023)
# sectors
SF=fa_index("bds2023_sec_fa.csv","sector"); S=rows("bds2023_sec.csv"); SI={(r["sector"],int(r["year"])):r for r in S}
sec=[]
for code,name in SECN.items():
  d=block(SF,code); d.update(code=code,name=name)
  r23,r22=SI[(code,2023)],SI[(code,2022)]
  d["firms_2023"]=num(r23["firms"]); d["estab_exit_rate_2023"]=num(r23["estabs_exit_rate"]); d["estab_entry_rate_2023"]=num(r23["estabs_entry_rate"])
  d["firm_death_rate_2023"]=num(r23["firmdeath_firms"])/num(r22["firms"])  # our calc: firm deaths during year to Mar 2023 / firms in Mar 2022
  dr=[num(SI[(code,y)]["firmdeath_firms"])/num(SI[(code,y-1)]["firms"]) for y in range(2014,2024)]
  d["firm_death_rate_avg_2014_2023"]=sum(dr)/len(dr)
  d["exit_by_age_2023"]={a:num(SF[(code,2023,a)]["estabs_exit_rate"]) for a in ["b) 1","c) 2","f) 5","g) 6 to 10","h) 11 to 15","k) 26+"] if (code,2023,a) in SF}
  sec.append(d)
out["sectors"]=sec
# Utah vs US (all sectors)
STF=fa_index("bds2023_st_fa.csv","st"); out["ut"]=block(STF,"49")
# all states 5-yr survival (2018 cohort) for rank
st=[(k,surv(STF,k,2023,5)) for k in sorted({k for k,_,_ in STF})]
st=[x for x in st if x[1] is not None]; st.sort(key=lambda x:-x[1])
out["ut_rank_s5_2023"]=[k for k,_ in st].index("49")+1; out["n_states"]=len(st)
# selected 4-digit industries (vintage-consistent NAICS 2017)
V4={"2381":"Foundation, structure and building exterior contractors (incl. roofing)","2382":"Building equipment contractors (electrical, plumbing, HVAC)",
 "4411":"Automobile dealers","4451":"Grocery stores","4453":"Beer, wine and liquor stores","4461":"Health and personal care stores (incl. pharmacies)","4471":"Gas stations",
 "5242":"Insurance agencies and brokerages","5311":"Lessors of real estate (incl. self-storage)","5412":"Accounting, tax prep and payroll services","5419":"Other professional services (incl. veterinary)",
 "5617":"Services to buildings (janitorial, pest control, landscaping)","6212":"Offices of dentists","6244":"Child care services","7139":"Other amusement and recreation (incl. fitness centers)",
 "7211":"Traveler accommodation (hotels, motels)","7225":"Restaurants and other eating places","8111":"Automotive repair and maintenance","8121":"Personal care services (salons, barbers)","8123":"Drycleaning and laundry services"}
VF=fa_index("bds2023_vcn4_fa.csv","vcnaics4")
out["naics4"]=[dict(block(VF,k),code=k,name=v) for k,v in V4.items()]
json.dump(out,open(sys.argv[1] if len(sys.argv)>1 else "bds-survival.json","w"),indent=1)
r=lambda x:None if x is None else round(x,3)
print("US",{k:(r(v) if isinstance(v,float) else v) for k,v in out["us"].items() if k!="curve_2018"},[r(x) for x in out["us"]["curve_2018"]])
print("UT",r(out["ut"]["s5_2023"]),out["ut_rank_s5_2023"],out["n_states"],r(out["ut"]["s1_2023"]))
for d in sec: print(d["code"],d["name"][:30],r(d["s1_2023"]),r(d["s5_2023"]),r(d["s5_2018"]),r(d["firm_death_rate_2023"]),r(d["firm_death_rate_avg_2014_2023"]),d["estab_exit_rate_2023"],d["exit_by_age_2023"])
for d in out["naics4"]: print(d["code"],d["name"][:40],r(d["s1_2023"]),r(d["s5_2023"]),r(d["s5_2018"]),d["births_2018"],d["age5_2023"])
