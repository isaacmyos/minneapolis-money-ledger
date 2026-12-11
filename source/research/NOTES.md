# Research notes — Minneapolis budget site (as of Dec 10, 2026)

Everything below was read directly from the sources listed. File paths are relative to `research/`.

## Primary documents read

| Document | Where | Saved copy |
|---|---|---|
| 2027-28 Mayor's Recommended Budget (ClearGov budget book, published Aug 12, 2026) | https://city-minneapolis-mn-cleardoc.cleargov.com/26434/1075728/d | Page JSON: `raw/cg/*.json` (99 pages); rendered text: `raw/cgr/*.txt`; dynamic tables: `raw/cgr/*.data.json`, combined in `tables/cleargov_2027-28_recommended_dynamic_tables.json`; key images: `tables/cleargov_images/` |
| City budget landing page + subpages (process, planning steps, quick facts, LGA, archive) | https://www.minneapolismn.gov/government/budget/ | `raw/*.html` |
| City news releases on the 2027 budget (Aug 12 – Dec 10, 2026) and 2026 budget deal (Dec 16, 2025) | https://www.minneapolismn.gov/news/2026/... | `raw/news-*.html`, text in `raw/news-all.txt` |
| Mayor Frey's 2027 Recommended Budget Address (Aug 12, 2026) | https://www.minneapolismn.gov/government/mayor/speeches/2027-recommended-budget-address/ | `raw/speech-2027.txt` |
| 2025 Annual Comprehensive Financial Report (ACFR), dated June 30, 2026 | https://www.minneapolismn.gov/media/-www-content-assets/documents/2025-City-of-Minneapolis-Annual-Comprehensive-Financial-Report.pdf | `pdf/acfr-2025.pdf/.txt`; statistical schedules in `tables/acfr2025_*.txt` |
| 2019, 2020, 2021 Council Adopted Budget books | minneapolismn.gov/media/... (links in site Sources) | `pdf/2019-adopted.*`, `pdf/2020-adopted.*`, `pdf/2021-adopted.*` |
| State Auditor 2026 city summary budget data | https://www.osa.state.mn.us/media/uecjlvaa/cibudget_26_report.pdf | `pdf/osa-cibudget26.*` (read; not used in charts — governmental funds only) |
| BLS CPI-U annual averages | api.bls.gov series CUUR0000SA0 | `tables/bls-cpi*.json` |

## Could not access
* **LIMS (lims.minneapolismn.gov)** refused both shell and WebFetch requests (403/client error). This blocked: the 2026 Adopted Budget PDF, the 2022–2025 adopted budget PDFs, the Council's 2027 markup packet (file 2026-00942), the Dec 10 markup summary with vote counts, quarterly financial reports, and BET minutes. Amendment details therefore come from the City's own news releases plus news coverage (MinnPost, MPR News, CBS Minnesota/WCCO, KSTP, FOX 9), each attributed on the site.
* Star Tribune and Axios returned 429/403 to direct fetches; only their search-result summaries were seen. Not used for numbers.
* No City payroll or spending dataset was found on opendata.minneapolismn.gov.

## Key figures (with source)

### 2027-28 Mayor's Recommended Budget (ClearGov book, "Budget at a glance", "Budget summary")
* All funds: $2.3B ($2.15B excluding independent boards and transfers). Schedule 3 total: $2,285,554,460 (2027), $2,302,314,856 (2028 planned); 2026 adopted $2,170,315,900.
* Excluding boards & transfers (FY27 City spending page): 2024A $1,795,604,001; 2025A $1,903,541,891; 2026B $2,046,205,684; 2027R $2,153,208,435; 2028P $2,158,938,428.
* General Fund: $753,093,703 incl. transfers (Schedule 3 GF); $738,159,511 excl. transfers (+7.07% vs 2026 $689,441,818). 2026 adopted GF incl. transfers $708,057,064.
* Total levy $605,836,782 (+11.3%) vs 2026 adopted $544,545,056 (+8.0% over 2025). Component table (image 38f4018ebf769abab39d.png): GF 361.10M→413.02M (+14.4%); Park Board 94.96M→97.33M (+2.5%); Bond redemption 59.24M→63.09M; Permanent improvement 5.571M→11.85M; Pensions 11.94M→9.942M; TRA 1.632M; MBC 5.0M→3.875M; BET 0.102M; MPHA 5.0M.
* Five-year levy path: 2028 +6.4% ($644.7M), 2029 +3.6%, 2030 +4.1%, 2031 +3.7%, 2032 +5.0% ($757.4M).
* Median single-family homeowner: about +$409/yr (+$34/mo); a 0% levy would still mean +$131 because commercial values fell. Ward map (11.5% levy): median city-tax increase by ward 12.74%–20.41%.
* Market value AY2026 (taxes payable 2027): total $65.02B (+0.5%); commercial −8.2%, industrial −17.6%, residential +2.8%, apartment +2.3%. Net tax capacity total −0.9%.
* Per $1,000 of 2027 city property tax: Police $223; Other public service depts $185; Capital & debt $124; Fire $98; Public Works $70; Pensions & other $55; Mayor/Council/Attorney/Clerk/Auditor $44; Other community safety $26; Park Board $161; MPHA $8; MBC $6; BET <$1.
* Gap: "over $60 million" ($28–33M current-service-level gap + $20–30M department imbalances). Budget book: would have meant "over 17%" levy; Mayor's address and Aug 12 release: "more than 19 percent". Originally planned 2027 levy: 5.4%.
* Divestments $24M; GF strategic investments $33M; FTEs 4,284.94 (2026: 4,292.13; 2025: 4,272.62).
* MPD overtime: 2026 budget $2.3M vs $10.9M mid-year actual and $21.8M year-end forecast. MFD: $1M budget vs $2.8M mid-year, $6M forecast. Unbudgeted settlement-agreement costs over $4M.
* Investments: MPD overtime +$13.1M; cadets/CSOs +$4.3M (40 FTE); MPD contracts +$3.1M; MPD positions −17 (−$2.1M) → MPD GF +$18.43M; 15 firefighters (3.75 GF + 11.25 SAFER grant) + $3.4M overtime; 23 Community Safety Ambassadors +$2.28M while violence-interrupter/prevention contracts −$2.70M; settlement agreement contracts $4.05M (FPS); AHTF +$8.29M one-time (LAHA/CDBG); Minneapolis Homes +$1.6M; Elections +$1.0M (2027) / $7.3M (2028) one-time; opioid response +$1.37M; 911 embedded social worker $160K.
* Cuts: Health CLI/sustainability contracts −$3.66M; Civil Rights co-enforcement −$428K; CNCR consolidation (−9/+1 FTE; cultural media −$100K; Partnership Engagement Fund −$500K); Clerk −6 FTE, −$338K contracts; Regulatory Services −8 FTE; etc. (full list in `dept_changes.txt`).
* Revenues by category (all funds, excl. boards and transfers): see `tables/...dynamic_tables.json` page 1132659. 2027: taxes $673.8M; charges $777.1M; intergovernmental $224.5M; bonds $227.0M; total $2,160.1M.
* GF revenue 2027 (Schedule 2): taxes $465.1M; intergovernmental $95.1M; charges $64.7M; licenses $43.7M; transfers $54.0M; total $753.1M.
* LGA: certified $82,063,588 for 2027; $72.14M to GF, $9.68M MPRB, $0.25M MBC. 2026 LGA $81,754,808 (city LGA page).
* Local sales taxes 2027: $93.9M (sales & use $35.2M, entertainment $32.6M, food $11.5M, lodging $9.6M, liquor $4.9M).
* Reserves: policy 17% of next year's GF expenditures; 2026 requirement $109.1M; GF ended 2025 at $140.6M (budget basis) vs $209.2M end of 2024; "forecasted to continue decreasing by the end of 2026". Budget proposes no use of fund balance.
* CIP 2027–2032: $1.76B; 2027 $359.5M (Public Works $313.6M; Park Board $16.3M; Property Services $25.8M; MBC $2.1M; Arts $1.7M). By source 2027: levy-funded debt $115.0M, enterprise bonds $111.3M, federal $41.1M, MSA $16.6M, special assessments $15.7M. Street paving average $73.6M/yr. TIP $11.85M (2027), $43.4M (6 yrs).

### ACFR 2025 (audited actuals, $ thousands)
* Schedule 8 taxes levied: 2015 287,630; 2016 297,580; 2017 313,941; 2018 331,208; 2019 349,971; 2020 374,309; 2021 395,827; 2022 417,419; 2023 444,387; 2024 467,038; 2025 499,011.
* Schedule 2 expenses (gov + business-type), 2016–2025 by function. Total primary government: 1,100,608; 927,914; 985,190; 987,359; 1,080,192; 976,612; 1,116,621; 1,180,266; 1,299,278; 1,400,140.
* Schedule 3 GF fund balance: 2016 107,497 … 2024 209,175; 2025 137,545.
* Schedule 9 debt outstanding (primary gov): 2025 $959.8M, $2,219 per capita.
* Net pension liability (Statement of net position): governmental $327.3M, business-type $31.8M, primary government $359.1M.
* GF 2025: original appropriation $687.2M, final $731.0M; public safety $28.3M over budget "primarily due overtime issues due to staff shortages…"; overall GF overspending $9.0M.
* Population 2025: 432,603 (Schedule 14).

### Adopted levy % history (city-stated)
2019 5.67% (2019 book) · 2020 6.95% (2020 book) · 2021 5.75% (2021 book) · 2022 5.45% (Mayor's 2022 address; Star Tribune via search) · 2023 6.5% (Mayor's 2023-24 address; FOX 9) · 2024 6.2% (Mayor's 2024 address; Mayor's Dec 11, 2023 bulletin) · 2025 6.8% (Star Tribune Dec 11, 2024; Ward 1 newsletter) · 2026 8.0% (2027-28 book levy table; city Dec 16, 2025 release says BET max 8%) · 2027 proposed 11.3%, BET max 11.87%, Council markup after Dec 10: 9.89% (city Dec 10 release).

### Adopted budget headline totals (definitions vary)
2019 $1.70B incl. component units (2019 book) · 2020 $1.89B incl. component units (2020 book) · 2021 $1.45B excl. component units (2021 book) · 2022 ≈$1.6B (Mayor proposed $1.599B; Daily Planet/FOX 9) · 2023 $1.66B (Southwest Connector) · 2024 $1.84B excl. transfers & component units (City Quick Facts) · 2025 $1.91B (Quick Facts; Council-adopted expenses $1.880B per Ward 11 newsletter) · 2026 $2.05B excl. boards & transfers (2027-28 book) · 2027 proposed $2.15B excl. ($2.3B incl.).

## Status as of Dec 10, 2026 (City release "City Council begins markup process…", Dec 10, 2026)
* Budget Committee considered 8 of 59 amendments on Dec 10. Five levy-reduction amendments considered, four approved (biggest effect: Assessing, Communications, City Attorney). Budget Committee also passed a Financial Policies amendment creating a Minneapolis Climate Equity Fund.
* Levy: BET max 11.87%; Dec 10 actions cut more than $10.7M → 9.89%. Eight more levy-reduction amendments pending.
* Markup continues Fri Dec 11 10 a.m. and Mon Dec 14 1:30 p.m. (if necessary). Truth-in-Taxation hearing Tue Dec 15, 6:05 p.m.; Council votes immediately after. Must adopt by year end; 7 votes to adopt (city releases); Mayor may veto; 9 votes to override (MPR News, WCCO via others). Levy due to county Dec 28 (MPR News).
* Mayor Frey said Dec 10 he would veto the Council's amended budget as it stood; said he offered a compromise in the 8.5%–9.5% levy range (FOX 9, KSTP, CBS).

## Fact-check fixes (Dec 10, 2026, after REVIEW.md)
New sources read: Ward 8 newsletter (CM Stevenson, Nov 20, 2026: Climate Equity Fund, HOME Line, civilian investigators, Osman $3M Neighborhood Safety, Wonsley-led Zero Waste/PEF) `raw/ward8-nov20.html`; FOX 9 Aug 13, 2025 (2026 proposed 7.8%); MPR Dec 11, 2024 (2025 proposed 8.1%); KSTP BET article (Brandt/Bernstein quotes); FOX 9 Aug 16, 2026 (Park Board: $3.1M gap, 26 layoffs, Olsen quote) in `raw/rv-*.html`. Regulatory Services Homeless & Encampment division: 2026 $1,045,638 → 2027 $1,335,362 (`raw/cgr/1109020.data.json`). Insight News (AI-assisted) dropped as a source. No Dec 11 markup reporting found as of this update.
