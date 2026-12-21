"""Explainable preliminary checks, not AI inference or engineering approval."""
from design import analyze_network
from core import positive
def review_network(nodes,edges,source_ids,max_span_m):
    limit=positive(max_span_m)
    report=analyze_network(nodes,edges)
    graph={str(n["id"]).strip():set() for n in nodes}
    sources=set(source_ids)
    if not sources or not sources.issubset(graph): raise ValueError("Invalid source IDs")
    issues=[]
    for s in report["segments"]:
        a,b=s["start"],s["end"]
        graph[a].add(b); graph[b].add(a)
        if s["length_m"]>limit:
            issues.append(dict(code="SPAN_LIMIT",target=s["id"],severity="warning",explanation="Hat uzunluğu kullanıcı sınırını aşıyor.",action="Açıklık ve mekanik hesabı doğrulayın."))
    seen=set(sources); queue=list(sources)
    for a in queue:
        for b in sorted(graph[a]-seen):
            seen.add(b); queue.append(b)
    for k in sorted(set(graph)-seen):
        issues.append(dict(code="DISCONNECTED",target=k,severity="error",explanation="Düğüm hiçbir kaynakla bağlantılı değil.",action="Bağlantı geometrisini ve kaynak tanımını kontrol edin."))
    return dict(issues=issues,checked_nodes=len(graph),checked_segments=len(report["segments"]),requires_engineering_review=True)
