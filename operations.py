"""Read-only operational metrics and reproducible synthetic demand forecast."""
import math, random, statistics
HOURS=list(range(8,18))
PROFILE=[12,35,43,30,15,23,32,20,14,8]
def history():
 r=random.Random(42)
 return [[max(0,round(v+r.gauss(0,4))) for v in PROFILE] for _ in range(35)]
def forecast(capacity=25):
 days=history(); train=days[:28]; test=days[28:]; pred=[statistics.mean(d[i] for d in train) for i in range(10)]
 mae=statistics.mean(abs(d[i]-pred[i]) for d in test for i in range(10)); backlog=0; rows=[]
 for h,p in zip(HOURS,pred):
  demand=round(p);backlog=max(0,backlog+demand-capacity);rows.append(dict(hour=h,arrivals=demand,capacity=capacity,backlog=backlog))
 return dict(rows=rows,mae=round(mae,2),train_days=28,test_days=7,source='Synthetic history; hourly mean model')
def metrics(state):
 now=state['now']; rows=[]
 for q in 'SALI':
  durations=[];active=0; overdue=0
  for t in state['tickets']:
   if t['original_category']!=q:continue
   starts=[e['at'] for e in state['events'] if e['ticket_id']==t['id'] and e['action']=='Interview started']
   end=(t['checked'] if q!='I' else min(starts,default=None));duration=max(0,((end if end is not None else now)-t['arrived'])/60);durations.append(duration)
   if end is None:active+=1;overdue+=duration>=60
  rows.append(dict(queue=q,count=len(durations),active=active,overdue=overdue,mean=round(statistics.mean(durations),1) if durations else None))
 return rows
