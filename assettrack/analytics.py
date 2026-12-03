import pandas as pd
import sqlite3

def audit(raw):
    d=raw.copy()
    for c in ['description','physical_label','item_code']:
        d[c]=d[c].fillna('').astype(str).str.strip()
    d['missing_description']=d.description.eq('')
    d['missing_label']=d.physical_label.eq('')
    d['duplicate_label']=~d.missing_label & d.physical_label.duplicated(keep=False)
    d['label_mismatch']=~d.missing_label & d.physical_label.ne(d.item_code)
    d['issue']=d[['missing_description','missing_label','duplicate_label','label_mismatch']].any(axis=1)
    d['priority']='None'
    d.loc[d.issue,'priority']='Medium'
    d.loc[d.duplicate_label | d.label_mismatch,'priority']='High'
    def action(r):
        a=[]
        if r.duplicate_label or r.label_mismatch: a.append('Verify physical identifiers against source records before correction')
        if r.missing_label: a.append('Locate and verify physical tag')
        if r.missing_description: a.append('Recover description from verified source')
        return '; '.join(a) or 'Routine review'
    d['recommended_action']=d.apply(action,axis=1)
    return d

def metrics(d,cost=26):
    n=len(d); missing=int(d.missing_description.sum())
    return dict(records=n,employees=d.employee_id.nunique(),missing=missing,flagged=int(d.issue.sum()),completeness=100*(n-missing)/n if n else 0,exposure=missing*cost)

def sql_query(d,query):
    with sqlite3.connect(':memory:') as conn:
        d.to_sql('inventory_records',conn,index=False)
        return pd.read_sql_query(query,conn)
