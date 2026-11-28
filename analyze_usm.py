"""Rebuild the USM-only report from cited local CSVs: python analyze_usm.py.
Actual current funds, nominal dollars; fiscal years end June 30.
Charts are embedded SVG, so pandas is the only dependency.
"""
from pathlib import Path
from html import escape
import math
import pandas as pd

ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'; OUT=ROOT/'results'
YEARS=[2019,2021,2022,2023,2024,2025]
EXP=['INSTRUCTION','RESEARCH','PUBLIC SERVICE','ACADEMIC SUPPORT','STUDENT SERVICES',
     'INSTITUTIONAL SUPPORT','OPERATION & MAINTENANCE','SCHOLARSHIPS','AUXILIARIES']
SPORTS=['Football','Basketball Men','Basketball Women','Baseball','Softball Women','Golf Men',
        'Golf Women','Volleyball Women','Track Men','Tennis Men','Tennis Women','Track Women','Soccer Women','Beach Volleyball']
REV=['Total Tuition and Fees','Total State Appropriations','Total Grants and Contracts',
     'Total Recovery of Indirect Costs','Investment Income','Endowment Income','Insurance Proceeds',
     'Total Sales & Services Education Departments','Total Other Sources','Total Auxiliary Enterprises']
COLORS=['#b48216','#256785','#9b3e45','#428164','#765794','#6c777c']

def money(x):
    return '—' if pd.isna(x) else ('−' if x<0 else '')+'$'+f'{abs(x):,.0f}'
def pct(a,b):
    return (b/a-1)*100 if pd.notna(a) and pd.notna(b) and a>0 and b>=0 else float('nan')
def wide(rows):
    return rows.pivot(index='fiscal_year',columns='line_item',values='amount_usd').reindex(YEARS)
def table(frame,kind='money'):
    f=frame.copy()
    for c in f:
        f[c]=f[c].map(lambda x:(('—' if pd.isna(x) else f'{x:+.1f}%') if str(c).endswith('%') else money(x)) if kind=='money' else ('—' if pd.isna(x) else f'{x:,.0f}' if kind=='count' else f'{x:+.1f}%'))
    return '<div class="scroll">'+f.to_html(border=0,escape=True,na_rep='—')+'</div>'
def svg_line(frame,unit='USD millions',scale=1e6):
    # Actual year coordinates preserve the two-year gap between FY2019 and FY2021.
    frame=frame.dropna(how='all'); vals=frame/scale
    hi=max(1,float(vals.max().max()))*1.13; lo=min(0,float(vals.min().min()))
    w=1000;h=355;x0=82;x1=930;y0=20;y1=240
    def xx(y):return x0+(y-2019)/6*(x1-x0)
    def yy(v):return y1-(v-lo)/(hi-lo)*(y1-y0)
    s=f'<svg role="img" aria-label="{escape(unit)} over fiscal years" viewBox="0 0 {w} {h}"><title>{escape(unit)} over fiscal years</title>'
    for i in range(5):
        v=lo+(hi-lo)*i/4;y=yy(v);s+=f'<path d="M{x0} {y}H{x1}" stroke="#dde2e5"/><text x="72" y="{y+4}" text-anchor="end">{v:,.1f}</text>'
    for year in YEARS:s+=f'<text x="{xx(year)}" y="264" text-anchor="middle">{year}</text>'
    s+=f'<text x="{x0}" y="14">{escape(unit)}</text>'
    for j,col in enumerate(vals):
        color=COLORS[j%len(COLORS)];v=vals[col].dropna()
        points=' '.join(f'{xx(y):.1f},{yy(n):.1f}' for y,n in v.items())
        s+=f'<polyline points="{points}" fill="none" stroke="{color}" stroke-width="3"/>'
        for y,n in v.items():s+=f'<circle cx="{xx(y)}" cy="{yy(n)}" r="4" fill="{color}"><title>{escape(str(col))}, FY{y}: {frame.loc[y,col]:,.2f}</title></circle>'
        lx=82+(j%2)*450;ly=290+(j//2)*23
        s+=f'<path d="M{lx} {ly-4}h20" stroke="{color}" stroke-width="3"/><text x="{lx+28}" y="{ly}">{escape(str(col))}</text>'
    return s+'</svg>'
def svg_bars(series,title):
    series=series.dropna();h=65+len(series)*33;left=365;right=905;lo=min(0,float(series.min()/1e6));hi=max(0,float(series.max()/1e6));span=hi-lo or 1
    def xx(v):return left+(v-lo)/span*(right-left)
    z=xx(0);s=f'<svg role="img" aria-label="{escape(title)}" viewBox="0 0 1100 {h}"><title>{escape(title)}</title><text x="{left}" y="20">{escape(title)} · USD millions</text>'
    for j,(lab,n) in enumerate(series.items()):
        v=n/1e6;y=40+j*33;x=xx(v);s+=f'<text x="350" y="{y+17}" text-anchor="end">{escape(str(lab))}</text><rect x="{min(z,x)}" y="{y}" width="{max(1,abs(x-z))}" height="23" fill="{"#ad5352" if v<0 else "#477c6b"}"/><text x="{max(z,x)+8}" y="{y+17}">{v:,.2f}</text>'
    return s+'</svg>'
def main():
    OUT.mkdir(exist_ok=True)
    u=pd.read_csv(DATA/'university.csv');u['line_item']=u.line_item.replace({'Total Sales & Services Education Depts':'Total Sales & Services Education Departments'});a=pd.read_csv(DATA/'athletics_auxiliary.csv')
    t=pd.read_csv(DATA/'transfers.csv');f=pd.read_csv(DATA/'foundation.csv');e=pd.read_csv(DATA/'enrollment.csv').set_index('fiscal_year').reindex(YEARS)
    cats=u[(u.kind=='expense')&u.line_item.isin(['TOTAL '+s for s in EXP])].drop_duplicates(['fiscal_year','line_item'],keep='last')
    cw=wide(cats);cw.columns=cw.columns.str.removeprefix('TOTAL ').str.title()
    overall=wide(u[u.row_role=='grand_total']).rename(columns={'TOTAL REPORT':'Spending','Total Current Funds Revenues':'Revenue'})[['Revenue','Spending']]
    rw=wide(u[(u.kind=='revenue')&u.line_item.isin(REV)])[REV]
    rw.columns=rw.columns.str.removeprefix('Total ')
    aw=wide(a);at=wide(u[u.line_item=='TOTAL INTERCOLLEGIATE ATHLETICS']).iloc[:,0]
    net=aw['Mandatory Transfers In'].combine_first(aw['Transfers In (Out)'])
    funding=aw[['Other','Commissions & Royalties','Private Gifts','Tuition and Fees Allocated']].copy()
    funding['Transfers In (Out) / Mandatory Transfers In']=net
    named=t[t.line_item.isin(['Athletic Operations Subsidy','Athletic Tuition Waivers'])].pivot(index='fiscal_year',columns='line_item',values='general_fund').reindex(YEARS)
    tr=named.copy();tr['Named General Fund transfers (sum)']=named.sum(axis=1,min_count=2);tr['All net athletics transfers (Schedule IV)']=net
    tr['Net transfers less named General Fund transfers']=net-tr['Named General Fund transfers (sum)']
    athletics=pd.DataFrame({'Intercollegiate athletics (all current funds)':at,'Auxiliary athletics spending':aw['Total Expenditures'],'Auxiliary athletics revenue':aw['Total Revenues'],'Net transfers into auxiliary athletics':net})
    sports=wide(u[(u.kind=='expense')&(u.subsection=='INTERCOLLEGIATE ATHLETICS')&u.line_item.isin(SPORTS)])[SPORTS]
    # Only rows before the reported athletics subtotal belong to the athletics accounts.
    central_rows=[]
    for year in YEARS:
        block=u[(u.fiscal_year==year)&(u.kind=='expense')&(u.subsection=='INTERCOLLEGIATE ATHLETICS')]
        for _,r in block.iterrows():
            if r.line_item=='TOTAL INTERCOLLEGIATE ATHLETICS':break
            if r.row_role=='detail' and r.line_item not in SPORTS:central_rows.append(r)
    central=wide(pd.DataFrame(central_rows))
    fundparts={fn:cats[cats.line_item=='TOTAL '+fn].set_index('fiscal_year')[['general_fund','auxiliary_fund','designated_fund','restricted_fund']].reindex(YEARS) for fn in ['RESEARCH','STUDENT SERVICES']}
    for frame in fundparts.values():frame.columns=['General Fund','Auxiliary Fund','Designated Fund','Restricted Fund']
    # Exact same-name accounts within the same source function. Missing records stay missing.
    d=u[(u.kind=='expense')&(u.row_role=='detail')&u.functional_category.isin(EXP[:7])].copy()
    d=d[~d.line_item.str.contains('Work Study|Internal Services|Compensated Absences|Indirect Cost',case=False,regex=True)]
    dw=d.groupby(['fiscal_year','functional_category','line_item']).amount_usd.sum().unstack(0).reindex(columns=YEARS)
    matched=dw.dropna(subset=[2024,2025]);dd=(matched[2025]-matched[2024]).sort_values()
    selected=pd.concat([dd.head(5),dd.tail(5)]).sort_values()
    function_unit_table=matched.loc[selected.index,[2024,2025]].copy();function_unit_table['Change $']=selected
    function_unit_table.index=[fn.title()+' / '+lab for fn,lab in function_unit_table.index]
    net_units=d.groupby(['fiscal_year','line_item']).amount_usd.sum().unstack(0).reindex(columns=YEARS)
    net_matched=net_units.dropna(subset=[2024,2025]);net_delta=(net_matched[2025]-net_matched[2024]).sort_values()
    selected=pd.concat([net_delta.head(5),net_delta.tail(5)]).sort_values()
    unit_table=net_matched.loc[selected.index,[2024,2025]].copy();unit_table['Change $']=selected
    unit_table['Growth %']=[pct(r[2024],r[2025]) for _,r in unit_table.iterrows()]
    # Counts include athletes; this is institutional spending per enrolled student, not a non-athlete cost allocation.
    per=pd.DataFrame({'All current-fund spending / enrolled student':overall.Spending/e.total_students,'Instruction / enrolled student':cw.Instruction/e.total_students,'Student Services / enrolled student':cw['Student Services']/e.total_students})
    athlete_per=e.eada_expense_usd/e.athletes_reported
    fw=wide(f)
    # Export every displayed series plus traceable department comparisons and annual/period growth.
    groups={'Overall':overall,'University revenue':rw,'University expenditure functions':cw,'Athletics totals':athletics,'Athletics funding':funding,'Athletics transfers':tr,'Sport direct spending':sports,'Central athletics accounts':central,'Spending per enrolled student':per,'Foundation (separate entity)':fw}
    groups.update({fn.title()+' by fund':v for fn,v in fundparts.items()})
    units=dw.T;units.columns=[fn+' / '+lab for fn,lab in units.columns];groups['Reported unit/account']=units;groups['Same-name units summed across seven functions']=net_units.T
    rows=[]
    for scope,frame in groups.items():
        for label,series in frame.reindex(YEARS).items():
            row={'scope':scope,'category':label,**{f'FY{y}':series.loc[y] for y in YEARS}}
            for start,end in [(2019,2021),(2019,2025),(2021,2025),(2022,2025),(2021,2022),(2022,2023),(2023,2024),(2024,2025)]:
                row[f'change_{start}_{end}_usd']=series.loc[end]-series.loc[start]
                row[f'growth_{start}_{end}_pct']=pct(series.loc[start],series.loc[end])
            row['cagr_2019_2025_pct']=((series.loc[2025]/series.loc[2019])**(1/6)-1)*100 if pd.notna(series.loc[2019]) and series.loc[2019]>0 and series.loc[2025]>0 else float('nan')
            rows.append(row)
    changes=pd.DataFrame(rows);changes.to_csv(OUT/'changes.csv',index=False)
    summary=overall.join(athletics).join(e[['fall_year','total_students','athletes_reported']]).join(per)
    summary['EADA spending per reported athlete']=athlete_per;summary['Enrollment growth since previous observed year pct']=e.total_students.pct_change(fill_method=None)*100;summary.to_csv(OUT/'yearly_summary.csv',index_label='fiscal_year')
    assert cw.notna().all().all() and rw.notna().all().all() and sports.notna().all().all()
    adj=u[u.line_item=='Provision for Compensated Absences'].set_index('fiscal_year').amount_usd.reindex(YEARS).fillna(0)
    assert ((cw.sum(axis=1)+adj-overall.Spending).abs()<=3).all(), 'Function totals do not reconcile'
    assert ((rw.sum(axis=1)-overall.Revenue).abs()<=3).all(), 'Revenue categories do not reconcile'
    assert ((funding.iloc[:,:4].sum(axis=1)-aw['Total Revenues']).abs()<=2).all()
    assert ((sports.sum(axis=1)+central.sum(axis=1)-at).abs()<=10).all(), 'Sport and shared costs do not reconcile'
    assert at.loc[2025]==31967932 and overall.loc[2025,'Spending']==451770928
    sections=[]
    def section(title,body):sections.append(f'<section id="s{len(sections)+1}"><h2>{escape(title)}</h2>'+body+'</section>')
    def growth(frame):
        g=pd.DataFrame({f'{start}–2025':[pct(frame.loc[start,c],frame.loc[2025,c]) for c in frame] for start in [2019,2021,2022,2024]},index=frame.columns)
        return '<details><summary>Growth rates: pre-COVID, COVID, recent and last year</summary>'+table(g,'pct')+'<p>A dash means a missing, zero or negative baseline. FY2019–2021 is a two-year change, not one year. Annual changes and FY2019–2025 CAGR are in changes.csv.</p></details>'
    section('1. Overall money coming in and going out',svg_line(overall)+table(overall.T)+growth(overall)+'<p>USM current-fund spending rose '+money(overall.loc[2025,'Spending']-overall.loc[2019,'Spending'])+' ('+f'{pct(overall.loc[2019,"Spending"],overall.loc[2025,"Spending"]):.1f}%'+') from FY2019 to FY2025. These are actual expenditures, not approved budgets or cash payments. Current funds cover ongoing operations; they are not an all-funds capital/debt or consolidated GASB statement. Revenue minus spending here is not a university profit figure.</p>')
    section('2. Where university revenue comes from',svg_bars(rw.loc[2025].sort_values(ascending=False),'FY2025 revenue')+table(rw.T)+growth(rw)+'<p>Categories are USM Schedule I labels, with “Total” removed for readability. Grants and contracts include federal, state, local and private sources; they are not all research funding. Tuition revenue includes payments financed by aid, so it is not necessarily students’ out-of-pocket spending.</p>'+table(wide(u[(u.kind=='revenue')&u.line_item.isin(['Federal Grants & Contracts','State Grants & Contracts','Local Grants & Contracts','Private Grants and Contracts'])]).T))
    research_change=cw.loc[2025,'Research']-cw.loc[2024,'Research']
    section('3. Where university spending goes',svg_bars((cw.loc[2025]-cw.loc[2024]).sort_values(),'Change from FY2024 to FY2025')+table(cw.T)+growth(cw)+'<p><b>Research had the largest functional decline:</b> '+money(research_change)+'. Auxiliaries had the largest increase. Auxiliaries include athletics, housing and other operations, and changes to internal-service/indirect-cost adjustments affect comparisons. <b>Institutional Support means university administration, not funding provided to athletics.</b> Athletics is already inside university totals.</p><p>Instruction is teaching; Academic Support supports teaching and research; Student Services is a separate student-support function. The source categories are preserved. The compensated-absence adjustment below completes the reconciliation to total spending (rounding differences up to $2).</p>'+table(pd.DataFrame({'Provision for Compensated Absences':adj}).T)+'<h3>Research: which funds changed?</h3>'+table(fundparts['RESEARCH'].T)+'<h3>Student Services: which funds changed?</h3>'+table(fundparts['STUDENT SERVICES'].T)+'<p>Restricted research spending fell $15,986,083 in FY2025, while designated research spending rose $3,602,710. Restricted funds include more than federal grants; these figures alone cannot identify federal cancellations.</p><h3>Were federal cuts responsible?</h3><p>USM explicitly says it canceled the College of Arts and Sciences graduate research grant competition for 2024–25 because of uncertainty about federal funding. This documents one response to uncertainty, not a measured federal award loss or an explanation for the full '+money(-research_change)+' research decline. FY2025 began July 1, 2024, before the January 2025 change of administration; FY2024 declines cannot be attributed to that later administration. Grant-by-grant cancellations, project end dates and spending records are needed to separate policy effects from timing, completed projects and accounting changes. <a href="https://www.usm.edu/arts-sciences/graduate-student-awards-funding.php">USM notice</a>.</p>')
    bars=selected.copy()
    section('4. Which reported units changed most?',svg_bars(bars,'Five largest decreases and increases, FY2024–2025')+table(unit_table)+'<p>For each exact reported unit name, this view sums its accounts across Instruction, Research, Public Service, Academic Support, Student Services, Institutional Support and Operation &amp; Maintenance. Scholarships and auxiliary businesses are excluded. This is an explicit same-name account sum, not an inferred school or department grouping. A lower account balance is not automatically a department budget cut. Names may be truncated; reorganizations, project completions and charges moved between accounts can change results. Accounts absent in one year are not treated as zero. The complete comparisons, including percentages and earlier baselines, are in changes.csv.</p><p>For example, iTech Administration fell $2,440,064 under Institutional Support but rose $3,080,069 under Academic Support: those two accounts together increased $640,005. Looking at only the declining function would give a misleading impression of the unit.</p><details><summary>Largest changes within individual functions</summary>'+table(function_unit_table)+'</details>')
    section('5. Athletics: funding, spending and transfers',svg_line(athletics[['Intercollegiate athletics (all current funds)','Auxiliary athletics spending']])+table(athletics.T)+growth(athletics)+'<p><b>Consistent university scope:</b> intercollegiate athletics rose from $28,236,950 in FY2024 to $31,967,932 in FY2025, a '+f'{pct(at.loc[2024],at.loc[2025]):.1f}%'+ ' increase. The auxiliary-only fund has the detailed revenue breakdown below. It is narrower than the all-current-fund athletics total; do not mix these totals or add them together.</p><h3>Reported auxiliary athletics funding sources</h3>'+table(funding.T)+'<p>“Tuition and Fees Allocated” is a combined source category: '+money(aw.loc[2025,'Tuition and Fees Allocated'])+' in FY2025, equal to '+f'{aw.loc[2025,"Tuition and Fees Allocated"]/aw.loc[2025,"Total Expenditures"]*100:.1f}%'+ ' of auxiliary athletics spending. USM does not separate tuition from student fees here. “Other” is the reported sales-and-services line; tickets, media rights and guarantees cannot be separated from it using this schedule. Private Gifts is recorded gift revenue, not necessarily all fundraising commitments.</p><details><summary>Auxiliary athletics spending by reported cost type</summary>'+table(aw.reindex(columns=['Cost of Goods Sold','Salary','Wages','Fringe Benefits','Compensated Absences','Travel Expenses','Contractual Services','Commodities','Capital Non Equipment']).T)+'<p>Blank means the line was not reported in that year. Salary and wages are shown separately, as in Schedule IV.</p></details><h3>Named transfers to athletics</h3>'+table(tr.T)+'<p>Schedule XIII records the named General Fund transfers as positive outflows; Schedule IV records athletics’ net inflows. The final row is an arithmetic net difference, which can be negative; it is not an identified additional donor or department. In FY2025 the named General Fund transfers increased $142,556, while all net athletics transfers increased $2,320,452. <b>No reviewed report identifies a transfer from Research or Student Services to Athletics.</b> General Fund transfers cannot be divided into tuition, state support or other origins without transaction-level records. Transfers are internal movements, not additional university-wide revenue. FY2021 includes a $34,453 compensated-absence effect, so revenue plus net transfers exceeds expenditure by that amount.</p>')
    section('6. What athletics spends on each sport',svg_bars(sports.loc[2025].sort_values(ascending=False),'FY2025 directly recorded sport spending')+table(sports.T)+growth(sports)+'<p>These are the university’s sport accounts. They exclude costs recorded centrally, such as athletic scholarships, administration and facilities. No share of central costs has been invented for an individual sport. Sport accounts plus the central accounts below reconcile to the reported all-current-fund athletics total within rounding.</p><details><summary>Central athletics costs — exact dollar figures</summary>'+table(central.T)+'</details>')
    counts=e[['fall_year','total_students','undergraduates','graduates','athletes_reported']].rename(columns={'fall_year':'Fall count year','total_students':'All enrolled students','undergraduates':'Undergraduates','graduates':'Graduate students','athletes_reported':'EADA reported unduplicated athletes'})
    section('7. Enrollment and spending per head',svg_line(per,unit='USD thousands per enrolled student',scale=1000)+table(per.T)+'<h3>Enrollment used as the denominator</h3>'+table(counts.T,'count')+'<p>FY2019 uses fall 2018, FY2021 uses fall 2020, and so on: the fall term inside each July–June fiscal year. Headcounts include full-time and part-time students and athletes. These ratios are not the cost of educating a non-athlete: research, public service and auxiliaries also serve other people, and athletes use academic services too. A defensible non-athlete-only cost cannot be isolated from these reports.</p><h3>Athlete spending per head: one verified year</h3>'+table(pd.DataFrame({'EADA athletics spending':e.eada_expense_usd,'EADA spending / reported unduplicated athlete':athlete_per}).T)+'<p>The USM-hosted “2024 EADA Report” actually covers July 2022–June 2023. It reports $27,676,039 in expenses and 351 unduplicated participants (213 on men’s teams plus 138 on women’s teams), or '+money(athlete_per.loc[2023])+' per reported participant. The report notes seven male practice players in women’s basketball; no unreported adjustment has been made. EADA has a different accounting scope from the university fund schedules, so this is a separate calculation, not a direct cost ratio against teaching. Comparable athlete counts for the other years were not located; blanks are not zeros. See the <a href="../usm_sources/eada_2024.pdf">USM EADA report, pages 1–2 and 8</a>.</p>'+growth(per)+'<h3>Enrollment growth rates</h3>'+growth(e[['total_students']].rename(columns={'total_students':'All enrolled students'})))
    donations=fw[['Contributions','Nonfinancial contributions','Contributions and support for USM']].dropna(how='all')
    section('8. Donations: additional Foundation context',svg_line(donations)+table(donations.T)+'<p>The athletics Private Gifts series above covers all six comparison years. This separate USM Foundation series covers FY2022–FY2025 only. Contributions may include pledges; nonfinancial contributions are noncash gifts. Support provided to USM is a different measure from gifts received. Do not add these Foundation values to university revenue or infer that all Foundation gifts went to athletics. No FY2019/FY2021 Foundation amount is estimated here.</p>')
    nav=' · '.join(f'<a href="#s{i}">{lab}</a>' for i,lab in enumerate(['Overall','Revenue','Spending','Units','Athletics funding','Sports','Per head','Donations'],1))
    html='''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Southern Miss: where the money comes from and goes</title><style>
body{font:16px/1.55 system-ui,sans-serif;color:#23343c;background:#f5f5f0;margin:0}main{max-width:1180px;margin:auto;padding:30px}header,section{background:white;padding:26px 30px;margin:20px 0;border:1px solid #dce0dd;border-radius:8px}h1{font-size:32px;line-height:1.2}h2{font-size:24px}h3{font-size:18px;margin-top:25px}a{color:#226880}svg{width:100%;height:auto;font:13px system-ui}table{border-collapse:collapse;width:100%;font-size:12px;font-variant-numeric:tabular-nums}td,th{padding:9px 7px;text-align:right;border-bottom:1px solid #e0e4e3;white-space:nowrap}tbody th{text-align:left;white-space:normal;min-width:180px}thead{background:#edf1ef}.scroll{overflow-x:auto;margin:15px 0}details{margin:20px 0}summary{cursor:pointer;font-weight:600}.note{border-left:4px solid #b48216;padding-left:16px}nav{line-height:2}footer{padding:20px}@media(max-width:650px){main{padding:8px}section,header{padding:15px}h1{font-size:26px}}@media print{body{background:white}section{break-inside:avoid}details{display:block}svg{max-height:360px}}
</style></head><body><main><header><h1>Southern Miss: where the money comes from and goes</h1><p>FY2019 · FY2021 · FY2022–FY2025<br>Pre-COVID, COVID and recent years — USM reports only.</p><p class="note">Actual current-fund results in nominal dollars. Source categories are retained. Dollar tables sit immediately below each chart. FY2020 is not included; no missing year is filled with zero. Inflation is not removed. Source PDFs and page references are retained in the input CSVs.</p><nav>'''+nav+'</nav></header>'+''.join(sections)
    registry=pd.read_csv(ROOT/'usm_sources/sources.csv')
    html+='<footer><h2>Sources and downloads</h2><p><a href="yearly_summary.csv">Yearly summary CSV</a> · <a href="changes.csv">All dollar changes and growth rates CSV</a> · <a href="../analyze_usm.py">Rebuild Python script</a> · <a href="../README.txt">Definitions and limitations</a></p><details><summary>Official source reports</summary><ul>'
    for _,r in registry.iterrows():html+=f'<li><a href="../{escape(r["file"])}">{escape(r.source_id)}</a> · <a href="{escape(r.url)}">official source</a></li>'
    html+='</ul></details><p>Source schedules: I — revenue; II — university functions, units and sports; IV — auxiliary athletics funding and spending; XIII — transfers. These scopes overlap and must not be added together. Prepared November 28, 2026.</p></footer></main></body></html>'
    (OUT/'USM_report.html').write_text(html,encoding='utf-8')
    print('Created one report and two result CSVs. Validated six years, revenue/function totals, athletics funding, and sport/shared-cost reconciliation.')
    print(unit_table.to_string())
if __name__=='__main__':main()

