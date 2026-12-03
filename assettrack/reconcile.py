"""Batch quality pipeline; source remains unchanged."""
import argparse,json,pathlib,pandas as pd
from analytics import audit,metrics

def run(source,out):
 d=pd.read_csv(source,dtype=str);required={'record_id','employee_id','description','physical_label','item_code'}
 if not required.issubset(d.columns):raise ValueError('Missing columns: '+', '.join(sorted(required-set(d.columns))))
 d=audit(d);out=pathlib.Path(out);out.mkdir(parents=True,exist_ok=True);d[d.issue].to_csv(out/'exceptions.csv',index=False);m=metrics(d);(out/'metrics.json').write_text(json.dumps(m,indent=2));return m
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--source',default='data/inventory_records.csv');p.add_argument('--out',default='reports');a=p.parse_args();print(run(a.source,a.out))
