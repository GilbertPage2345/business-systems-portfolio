from pathlib import Path
import pandas as pd
from analytics import audit, metrics, sql_query

def test_demo():
    d=audit(pd.read_csv(Path(__file__).parents[1]/'data/inventory_records.csv'))
    m=metrics(d)
    assert m['records']==200 and m['employees']==100 and m['missing']==40
    assert m['exposure']==1040 and m['completeness']==80
    assert sql_query(d,'SELECT SUM(missing_description) AS n FROM inventory_records').iloc[0,0]==40

def test_flags():
    d=audit(pd.DataFrame({'description':[' ',None,'ok','ok'],'physical_label':['A','A','','D'],'item_code':['A','B','C','D'],'employee_id':['1','2','3','4']}))
    assert d.priority.tolist()==['High','High','Medium','None']
    assert d.duplicate_label.tolist()==[True,True,False,False]
    assert metrics(d,10)['exposure']==20
    assert metrics(d.iloc[:0])['completeness']==0
