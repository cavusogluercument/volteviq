"""Critical path scheduling with finish-to-start dependencies and integer workdays."""
def critical_path(tasks):
    data={}
    for t in tasks:
        k=t["id"]; d=t["duration"]; deps=t.get("depends_on",[])
        if not isinstance(k,str) or not k.strip() or k in data or type(d) is not int or d<0 or not isinstance(deps,list) or len(set(deps))!=len(deps): raise ValueError("Invalid activity")
        data[k]=(d,deps)
    if not data: raise ValueError("Empty schedule")
    if any(p not in data for d,ps in data.values() for p in ps): raise ValueError("Unknown predecessor")
    order=[]; early={}; pending=set(data)
    while pending:
        ready=sorted(k for k in pending if all(p in early for p in data[k][1]))
        if not ready: raise ValueError("Dependency cycle")
        for k in ready:
            d,ps=data[k]; start=max((early[p][1] for p in ps),default=0)
            early[k]=(start,start+d); order.append(k); pending.remove(k)
    finish=max(e[1] for e in early.values())
    successors={k:[] for k in data}
    for k,(d,ps) in data.items():
        for p in ps: successors[p].append(k)
    late={}
    for k in reversed(order):
        end=min((late[s][0] for s in successors[k]),default=finish)
        late[k]=(end-data[k][0],end)
    rows=[dict(id=k,early_start=early[k][0],early_finish=early[k][1],late_start=late[k][0],late_finish=late[k][1],float_days=late[k][0]-early[k][0],critical=late[k][0]==early[k][0]) for k in order]
    return dict(duration_days=finish,activities=rows,critical_activities=[r["id"] for r in rows if r["critical"]])
