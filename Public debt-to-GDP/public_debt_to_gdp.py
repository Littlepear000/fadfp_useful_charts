from fadfpdata import EcosData, Dummy
import pandaspro as cpd

update_date = '20251016'
excelfile = fr'Public debt-to-GDP/Public Debt to GDP ratio_{update_date}.xlsx'

dum = Dummy()
inc_dict = {
    'Global': dum.noagg,
    'United States': [111],
    'China': [924],
}

weo = EcosData().query('year >= 2000')
weo.export_agg_detail(
    indicator='ggxwdg_gdp',
    weight='ngdpd',
    group_dict=inc_dict,
    export=True,
    excel_file=excelfile,
    sheet_name='chart',
    start_cell='B2',
)

ps = cpd.PutxlSet(excelfile)
ps.putxl('', sheet_name='chart', cell='D3') # Global debt for 2000 should be missing


temp = weo.agg_mean('ggxwdg_gdp', group_dict={'World no US and China': [i for i in dum.noagg if i not in [111, 924]]}, weight='ngdpd')