#!/usr/bin/env python3
"""Builds public/data.json for the Minneapolis budget site.

Every figure comes from a source saved under research/. Tables from the
2027-28 Mayor's Recommended Budget are parsed straight from the rendered
ClearGov pages (research/raw/cgr/*.txt) so they cannot drift from the source.
Hand-entered values carry a comment with the page or document they came from.
"""
import json, re, os

import pathlib
R = str(pathlib.Path(__file__).resolve().parent.parent / 'research' / 'raw' / 'cgr') + '/'
import pathlib
_SRC = pathlib.Path(__file__).resolve().parent.parent
OUT = str(_SRC.parent / 'data.json')


def table(pid, title=None):
    """Parse a tab-separated 'Category' table from a rendered ClearGov page."""
    t = open(R + pid + '.txt').read()
    t = re.sub(r'(?s)Interactive chart.*?End of interactive chart\.', '', t)
    lines = t.split('\n')
    start = 0
    if title:
        start = next(i for i, l in enumerate(lines) if l.strip() == title)
    i = next(i for i in range(start, len(lines)) if lines[i].startswith('Category\t'))
    rows = {}
    for l in lines[i + 1:]:
        if not l.strip():
            continue
        if '\t' not in l:
            break
        p = l.split('\t')
        def num(x):
            x = x.strip().replace('$', '').replace(',', '')
            if x in ('-', ''):
                return 0.0
            return float(x)
        rows[p[0].strip()] = [num(x) for x in p[1:]]
        if p[0].startswith('Total'):
            break
    return rows


def m(x):  # dollars -> $ millions, 3 decimals
    return round(x / 1e6, 3)


D = {'asof': '2026-12-10', 'asofText': 'December 10, 2026'}

# ---------- Population and CPI ----------
# ACFR 2025, Schedule 14 (population); BLS CPI-U annual averages (CUUR0000SA0)
D['pop'] = {2016: 413645, 2017: 422326, 2018: 425403, 2019: 435885, 2020: 429954, 2021: 435105,
            2022: 429292, 2023: 432388, 2024: 435483, 2025: 432603}
D['cpi'] = {2015: 237.017, 2016: 240.007, 2017: 245.120, 2018: 251.107, 2019: 255.657, 2020: 258.811,
            2021: 270.970, 2022: 292.655, 2023: 304.702, 2024: 313.689, 2025: 321.943}

# ---------- 2027-28 recommended budget tables (ClearGov) ----------
YRS = ['2024 actual', '2025 actual', '2026 adopted', '2027 proposed', '2028 planned']
D['cols'] = YRS
rev = table('1132659')            # FY27 City revenues: revenues by category, excl. boards & transfers
D['revCat'] = {k: [m(v) for v in vals] for k, vals in rev.items() if k not in ('Revenues',)}
exp = table('1140466')            # FY27 City spending: expenditures by expense category
D['expCat'] = {k: [m(v) for v in vals] for k, vals in exp.items()}
gfe = table('1136989')            # General Fund expenditures by expense category (excl. transfers)
D['gfExpCat'] = {k: [m(v) for v in vals] for k, vals in gfe.items()}
gfr = table('1131432')            # Schedule 2 - General Fund revenues (incl. transfers)
D['gfRev'] = {k: [m(v) for v in vals] for k, vals in gfr.items()}
allrev = table('1131429')         # Schedule 2 revenues by type, all funds incl. transfers
D['allRev'] = {k: [m(v) for v in vals] for k, vals in allrev.items() if k != 'Revenues'}
dep = table('1133398')            # Schedule 3: expenses by department, all funds
D['deptAll'] = {k: [m(v) for v in vals] for k, vals in dep.items()}
dgf = table('1133399')            # Schedule 3: General Fund by department
D['deptGF'] = {k: [m(v) for v in vals] for k, vals in dgf.items()}
fte = table('1075749')            # Schedule 5: FTE by department (2025-2028 budgeted)
D['fte'] = fte
D['fteCols'] = ['2025', '2026', '2027 proposed', '2028 planned']
# Schedule 3 by fund type (2027 proposed totals) - pages 1133399, 1138141, 1138136, 1138134, 1138121, 1138138, 1138124
fund_pages = [('General Fund', '1133399'), ('Special revenue funds', '1138141'), ('Enterprise funds (water, sewer, trash, parking)', '1138136'),
              ('Internal service funds', '1138138'), ('Capital project funds', '1138121'), ('Debt service funds', '1138134'),
              ('Capital for independent boards', '1138124')]
D['funds'] = []
for name, pid in fund_pages:
    t = table(pid)
    tot = [v for k, v in t.items() if k.startswith('Total')][0]
    D['funds'].append([name, [m(v) for v in tot]])
D['lga'] = {'2027': 82.063588, 'gf': [m(v) for v in table('1130989')['General Fund']],
            '2026total': 81.754808}  # LGA page of book; 2026 total from City LGA web page
sal = table('1130882')
D['salesTax'] = {k: [m(v) for v in vals] for k, vals in sal.items()}

# ---------- Property tax levy ----------
# Levy components 2026 adopted vs 2027 proposed: book, "Budget at a glance" table image 38f4018ebf769abab39d.png
D['levyParts'] = [
    ['City General Fund', 361.100552, 413.016683],
    ['Park Board', 94.956722, 97.330640],
    ['Bond redemption (debt)', 59.240000, 63.088000],
    ['Permanent improvement (pay-as-you-go capital)', 5.571000, 11.850000],
    ['Closed pension funds', 11.942323, 9.942000],
    ["Teachers' retirement (TRA)", 1.632323, 1.632323],
    ['Municipal Building Commission', 5.000000, 3.875000],
    ['Public Housing Authority (MPHA)', 5.000000, 5.000000],
    ['Board of Estimate & Taxation', 0.102136, 0.102136],
]
D['levyTotal'] = {'2026': 544.545056, '2027': 605.836782}
# Five-year direction (same image): total levy and % change
D['levyPlan'] = [[2027, 605.837, 11.3], [2028, 644.677, 6.4], [2029, 667.927, 3.6], [2030, 695.369, 4.1],
                 [2031, 721.435, 3.7], [2032, 757.399, 5.0]]
# ACFR 2025 Schedule 8, taxes levied ($ thousands -> $M), 2015-2025
D['levyACFR'] = {2015: 287.630, 2016: 297.580, 2017: 313.941, 2018: 331.208, 2019: 349.971, 2020: 374.309,
                 2021: 395.827, 2022: 417.419, 2023: 444.387, 2024: 467.038, 2025: 499.011}
# Adopted levy % change as stated by the City or reported at adoption (source key in 3rd item)
D['levyPct'] = [[2019, 5.67, 'b2019'], [2020, 6.95, 'b2020'], [2021, 5.75, 'b2021'], [2022, 5.45, 'n2022'],
                [2023, 6.5, 'n2023'], [2024, 6.2, 'n2024'], [2025, 6.8, 'n2025'], [2026, 8.0, 'rec'],
                [2027, 11.3, 'rec']]
# Per $1,000 of 2027 city property tax (book, Budget summary)
D['per1000'] = [['Police', 223], ['Other public service departments', 185], ['Capital and debt', 124], ['Fire', 98],
                ['Public Works', 70], ['Pensions and other', 55], ['Mayor, Council, Attorney, Clerk, Auditor', 44],
                ['Other community safety departments', 26], ['Park Board', 161], ['Public Housing Authority', 8],
                ['Municipal Building Commission', 6]]
# Estimated market value by property type, $ (book, FY27 City revenues page)
D['emv'] = [['Residential', 40606417300, 41753015800], ['Apartment', 13357083100, 13660808200],
            ['Commercial', 8306412900, 7627525600], ['Industrial', 2374527800, 1957063200],
            ['Farm and other', 2237800 + 24202100, 2237700 + 16575100]]
D['emvTotal'] = [64670881000, 65017225600]

# ---------- Capital ----------
# CIP page (1075736): six-year plan by department and 2027 funding sources (1075752)
D['cip'] = {
    'years': [2027, 2028, 2029, 2030, 2031, 2032],
    'dept': [['Public Works', [313.552, 303.590, 260.121, 221.195375, 248.506625, 226.349338]],
             ['Property Services', [25.8035, 12.4355, 11.725, 12.5, 2.0, 0]],
             ['Park Board', [16.319, 16.865, 17.432, 18.022, 18.636, 18.636]],
             ['Municipal Building Commission', [2.075, 2.625, 3.75, 0.575, 0, 0]],
             ['Arts & Cultural Affairs', [1.725, 1.575, 1.125, 1.153125, 1.187719, 1.22335]]],
    'total': [359.4745, 337.0905, 294.153, 253.4455, 270.330344, 246.208688],
    'src2027': [['Borrowing repaid by property taxes', 114.972], ['Utility revenue bonds', 111.25],
                ['Federal grants', 41.105], ['State road aid (MSA)', 16.6], ['Special assessments', 15.706],
                ['Water, sewer, stormwater and parking revenue', 10.0 + 5.0 + 8.35 + 6.0 + 1.657],
                ['Other services provided', 8.1], ['General Fund cash', 8.198], ['County grants', 7.5915],
                ['Other', 2.18 + 0.203 + 0.21 + 1.219 + 1.133]],
    'streetAvg': 73.6, 'tip2027': 11.85, 'tip6': 43.4,
}

# ---------- ACFR history (audited actuals, $ thousands -> $M) ----------
A = {
    'years': list(range(2016, 2026)),
    'exp': {
        'Public safety': [390053, 323498, 294822, 295247, 341681, 258226, 305773, 361983, 354768, 458177],
        'Public works': [106705, 58174, 96934, 154329, 208981, 139454, 122374, 142916, 164515, 168113],
        'Community planning & economic development': [181537, 149145, 173362, 196477, 186579, 194183, 228526, 198412, 212458, 209914],
        'General government': [128137, 102171, 103781, 31300, 25088, 85640, 117462, 139362, 166241, 144816],
        'Health and welfare': [25494, 25483, 24983, 26592, 32211, 35518, 43037, 36191, 51675, 47892],
        'Culture and recreation': [7544, 11252, 9103, 9531, 11901, 6027, 9487, 14532, 11029, 16892],
        'Interest on debt': [13611, 15121, 18054, 18958, 20555, 17497, 19042, 19054, 18666, 21770],
        'Business-type activities (utilities, parking, some CPED)': [
            54030 + 36009 + 67826 + 50020 + 33312 + 6330, 58250 + 34518 + 59536 + 48758 + 36087 + 5921,
            65209 + 34182 + 58068 + 64727 + 36528 + 5437, 63066 + 34524 + 68792 + 50532 + 33295 + 4716,
            67919 + 36138 + 67124 + 41976 + 36152 + 3887, 62993 + 31249 + 68657 + 38056 + 36206 + 2906,
            68932 + 34453 + 70112 + 46072 + 34363 + 16988, 62338 + 39020 + 76673 + 50466 + 37947 + 1372,
            79226 + 44638 + 81087 + 60954 + 52755 + 1266, 84633 + 43893 + 82674 + 65180 + 54885 + 1301],
    },
    'total': [1100608, 927914, 985190, 987359, 1080192, 976612, 1116621, 1180266, 1299278, 1400140],
    'rev': {
        'Property taxes (incl. fiscal disparities)': [247708, 278088, 271192, 287049, 308146, 329021, 369767, 383051, 393836, 398622],
        'Local sales & entertainment taxes': [80851, 83266, 89794, 89182, 49290, 33133, 66666, 77608, 87328, 87923],
        'Franchise fees on utilities': [29515, 32143, 34772, 32370, 31181, 33635, 40758 + 339, 40122 + 356, 43973 + 338, 46746 + 337],
        'Local Government Aid': [68391, 68543, 69683, 69754, 71821, 68815, 68845, 65518 + 3, 74934 + 855, 80329],
        'Grants (operating and capital)': [132535 + 14255 + 5089, 137377 + 11356 + 6988, 130724 + 9054 + 5771,
                                           122641 + 15529 + 3996, 124193 + 37366 + 4573 + 1664, 139521 + 5526 + 3561,
                                           256696 + 812 + 4323, 230554 + 7433 + 4407, 230500 + 5275 + 14091, 192277 + 7475 + 14120],
        'Charges for services (incl. utility bills)': [
            5886 + 17051 + 43236 + 2498 + 71370 + 64289 + 37432 + 78963 + 62837 + 36988 + 6101,
            1215 + 17681 + 60640 + 2830 + 69946 + 67978 + 39974 + 81070 + 68472 + 38103 + 5735,
            14051 + 19764 + 25397 + 2809 + 87235 + 73387 + 39385 + 82500 + 71112 + 38541 + 4792,
            22147 + 21300 + 51362 + 3119 + 86790 + 81944 + 42287 + 81940 + 71755 + 39497 + 4703,
            13731 + 15902 + 32971 + 2541 + 56580 + 82955 + 43464 + 84753 + 43524 + 40167 + 3890,
            12765 + 18707 + 28416 + 2703 + 59577 + 86481 + 43576 + 85963 + 43247 + 42393 + 2907,
            21717 + 16346 + 42462 + 2863 + 77531 + 95014 + 45498 + 88399 + 53963 + 43610 + 16453,
            8549 + 17332 + 41348 + 2719 + 60531 + 91463 + 46372 + 94578 + 62563 + 44457 + 824,
            31101 + 16949 + 55363 + 3475 + 70398 + 95016 + 47469 + 96171 + 67974 + 48064 + 963,
            24792 + 16936 + 52468 + 3064 + 56310 + 102808 + 50332 + 98287 + 77502 + 51005 + 897],
    },
    'gfBal': [107497, 117098, 104196, 128040, 167654, 142828, 173717, 210370, 209175, 137545],
    'debt': [763600, 764882, 782404, 851974, 829988, 879064, 897403, 904460, 929140, 959813],
    'debtPerCap': [1851, 1849, 1853, 2003, 1904, 2045, 2066, 2070, 2134, 2219],
}
A['exp'] = {k: [round(v / 1000, 1) for v in vals] for k, vals in A['exp'].items()}
A['rev'] = {k: [round(v / 1000, 1) for v in vals] for k, vals in A['rev'].items()}
for k in ('total', 'gfBal', 'debt'):
    A[k] = [round(v / 1000, 1) for v in A[k]]
A['pension'] = {'gov': 327.343, 'bta': 31.777, 'primary': 359.120, 'withUnits': 397.172}
A['gf2025'] = {'orig': 687.228, 'final': 730.970, 'over': 9.016, 'safetyOver': 28.265}
D['acfr'] = A

json.dump(D, open(OUT, 'w'), separators=(',', ':'))
print('wrote', OUT, os.path.getsize(OUT), 'bytes')
print('deptAll keys', list(D['deptAll'])[:5], 'funds', [(f[0], f[1][3]) for f in D['funds']])
print('sum funds 2027', round(sum(f[1][3] for f in D['funds']), 3), 'schedule3 total', D['deptAll']['Total Expenditures'][3])
