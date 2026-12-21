"""Critical path worksheet for one evidenced route at a time. No network.
python timing.py reads EXHIBITS/Timing_inputs.csv and prints result CSV.
All times are offset-aware ISO timestamps normalized to UTC. Durations are
calendar-adjusted elapsed hours, including queues. Supply route-specific
calendars before computing durations. An inapplicable path must be
explicitly bypassed and evidenced. This check is not release authority.
"""
import csv,sys,datetime as dt
from pathlib import Path
U='Unknown'
def hours(x):
    if x in (None,'',U):return None
    d=dt.timedelta(hours=float(x))
    if d<dt.timedelta(0):raise ValueError('negative duration')
    return d
def stamp(x):
    if x in (None,'',U):return None
    d=dt.datetime.fromisoformat(x.replace('Z','+00:00'))
    if d.tzinfo is None:raise ValueError('explicit time zone required')
    return d.astimezone(dt.timezone.utc)
def stampout(x):return x.isoformat() if x is not None else U
def solve(rows):
    # The predecessor graph is entered in topological order, with freeze at
    # buyer approval and intake at receipt. Unrelated paths may run in parallel.
    ends={};leads={};bounds=[];out=[]
    for row in rows:
        stage=row['step']
        if stage in ends:raise ValueError('duplicate step')
        pred=row['predecessors'].split()
        single=row['disposition']
        if single not in ('required','cleared','inapplicable',U):raise ValueError(single)
        valid=row['record_id'] not in ('',U)
        start=stamp(row['earliest_ready_UTC'])
        due=stamp(row['deadline_UTC'])
        span=hours(row['elapsed_hours']);repeat=hours(row['additional_retest_hours'])
        if single=='inapplicable' and valid:
            if pred:raise ValueError('remove bypassed step and reconnect the graph')
            ends[stage]=leads[stage]=None
            out.append((stage,'n/a','n/a','n/a','n/a'));continue
        if single=='cleared' and valid:
            # Previously accepted milestone. Do not assign new lead time.
            end=stamp(row['completed_UTC'])
            lead=dt.timedelta(0) if end else None
        elif single=='required' and valid and span is not None and repeat is not None:
            times=[ends[p] for p in pred]
            if start is not None:times.append(start)
            dur=span+repeat
            end=max(times)+dur if times and None not in times else None
            previous=[leads[p] for p in pred]
            lead=max(previous,default=dt.timedelta(0))+dur if None not in previous else None
        else:end=lead=None
        ends[stage]=end;leads[stage]=lead
        if row['deadline_kind']!='none':
            if single=='cleared':
                if end is None or due is None or end>due:bounds.append(None)
            else:
                bounds.append(due-lead if due and lead is not None and end is not None else None)
        slack=(due-end).total_seconds()/3600 if due and end else U
        out.append((stage,stampout(end),stampout(due),slack,single))
    # Latest common origin is an upper bound. Individual fixed ready times,
    # holds and resource constraints must also pass the forward test.
    latest=min(bounds) if bounds and None not in bounds else None
    return out,stampout(latest)
if __name__=='__main__':
    data=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).parent/'EXHIBITS/Timing_inputs.csv'
    with data.open(encoding='utf-8-sig') as f: rows=list(csv.DictReader(f))
    w=csv.writer(sys.stdout);w.writerow(['route','basis','step','finish_UTC','deadline_UTC','slack_hours','disposition','latest_common_start_ceiling_UTC'])
    for k in dict.fromkeys((r['route'],r['basis']) for r in rows):
        entries,lim=solve([r for r in rows if (r['route'],r['basis'])==k])
        for x in entries:w.writerow([*k,*x,lim])
