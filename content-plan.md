# Content plan: next ~20 pages

Every page is built from a cited public source with a "last verified" date. No rules explainers; SBA content stays to financing data.

Industry deep dives (SBA 7(a)/504 FOIA: counts, median loan, charge-off, terms, acquisition share, plus BizBuySell figures where published):
1. Auto repair shops (NAICS 811111) — DONE Oct 28, 2026: docs/auto-repair-shop-sba-loan-data.html
2. Dental practices (621210) — DONE Oct 28, 2026: docs/dental-practice-sba-loan-data.html
3. Veterinary clinics (541940) — DONE Oct 28, 2026: docs/veterinary-clinic-sba-loan-data.html
4. Pest control (561710) — DONE Nov 4, 2026: docs/pest-control-business-sba-loan-data.html
5. Janitorial services (561720) — DONE Nov 4, 2026: docs/janitorial-business-sba-loan-data.html
6. Electrical contractors (238210) — DONE Nov 4, 2026: docs/electrical-contractor-sba-loan-data.html
7. Roofing contractors (238160) — DONE Nov 11, 2026: docs/roofing-contractor-sba-loan-data.html
8. Daycare / child care (624410) — DONE Nov 11, 2026: docs/daycare-child-care-sba-loan-data.html
9. Fitness centers (713940) — DONE Nov 11, 2026: docs/fitness-center-gym-sba-loan-data.html
10. Self-storage / lessors of miniwarehouses (531130) — DONE Nov 18, 2026: docs/self-storage-facility-sba-loan-data.html
11. Hotels and motels (721110) — DONE Nov 18, 2026: docs/hotel-motel-sba-loan-data.html
12. Gas stations with convenience stores (447110 / 457110) — DONE Nov 18, 2026: docs/gas-station-convenience-store-sba-loan-data.html

Cross-industry data pages:
13. Industry leaderboard: 7(a) charge-off rate, FY2010-2019, top 50 NAICS by loan count — DONE Nov 25, 2026: docs/sba-loan-chargeoff-leaderboard-top-50-industries.html
14. Franchise vs non-franchise loan outcomes (FranchiseCode field) — DONE Nov 25, 2026: docs/franchise-vs-independent-sba-loan-outcomes.html
15. SBA 504 loans: sizes and outcomes by industry — DONE Nov 25, 2026: docs/sba-504-loans-by-industry.html
16. Change-of-ownership loans by state: counts and median size — DONE Dec 2, 2026: docs/sba-business-acquisition-loans-by-state.html
17. Top lenders for change-of-ownership loans nationally (BankName) — DONE Dec 2, 2026: docs/top-sba-lenders-business-acquisition-loans.html
18. Loan size distribution for acquisitions (percentiles) — DONE Dec 2, 2026: docs/sba-acquisition-loan-size-percentiles.html
19. Quarterly "What businesses sell for" update (each new BizBuySell Insight Report) — checked Dec 9, 2026: latest published report is Q3 2026 (released Oct 20, 2026), which the page already reflects; next check when Q4 2026 is out (our estimate: around late Jan 2027, based on Q3 coming out Oct 20)
20. Census Business Dynamics: business survival/exit rates by industry (Census BDS) — DONE Dec 9, 2026: docs/business-survival-rates-by-industry.html

More industry deep dives (same template; add the NAICS code to CODES in data/analyze_industries.py and to DDS in build.py):
21. Plumbing / HVAC contractors (238220) — DONE Dec 9, 2026: docs/hvac-plumbing-contractor-sba-loan-data.html
22. Landscaping services (561730) — DONE Dec 9, 2026: docs/landscaping-business-sba-loan-data.html
23. Car washes (811192) — DONE Dec 16, 2026: docs/car-wash-sba-loan-data.html
24. Insurance agencies and brokerages (524210) — DONE Dec 16, 2026: docs/insurance-agency-sba-loan-data.html
25. Accounting / CPA and tax-prep firms (541211, 541213) — DONE Dec 16, 2026: docs/accounting-cpa-tax-prep-firm-sba-loan-data.html
26. Liquor stores (445310 / 445320 merged) — DONE Dec 23, 2026: docs/liquor-store-sba-loan-data.html
27. Pharmacies (446110 / 456110 merged) — DONE Dec 23, 2026: docs/pharmacy-sba-loan-data.html
28. Full-service and limited-service restaurants (722511, 722513), incl. franchise split — DONE Dec 23, 2026: docs/restaurant-sba-loan-data.html
29. Coin laundries and drycleaners (812310, 812320)
30. Hair, nail and beauty salons (812112, 812113)
31. Physical therapy / outpatient rehab offices (621340)
32. Trucking, general freight local and long-distance (484110, 484121)

More cross-industry data pages:
33. BLS Business Employment Dynamics: establishment survival by birth year and industry (BED survival tables)
34. BLS QCEW: establishment counts and average wages by industry, Utah vs U.S., latest year and 5-year change
35. Census BDS by firm size: exit rates for firms with 1-19 vs 20-499 employees, by sector
36. Census BDS Utah by sector: entry and exit rates, Utah vs U.S.
37. SBA 7(a) charge-off rates by business age at approval (startup vs existing vs change of ownership), FY2010-2019
38. SBA 7(a) acquisition loans by approval year: count and median size trend FY2020-FY2026

Refresh: re-run data/analyze_sba_7a.py, data/analyze_industries.py data/analyze_cross_industry.py and data/analyze_acquisitions.py (needs the 504 FOIA file and Census CBP files) each quarter when SBA posts new FOIA files. Re-run data/analyze_bds.py when Census publishes a new BDS release (2023 release used Dec 9, 2026).
Affiliate slots in HTML are marked `<!-- AFFILIATE-SLOT:name -->`.
