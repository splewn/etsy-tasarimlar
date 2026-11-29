import json,sys,re
d=json.load(open(sys.argv[1])); ok=True
for x in d:
    t=x["title"]; w=[re.sub(r'[^a-z]','',s.lower()) for s in re.split(r'[\s,]+',t) if s]
    stop={"and","for","with","in","or","on","the","of","a","at"}
    rep=[k for k in set(w) if w.count(k)>1 and k not in stop]
    errs=[]
    if len(t)>140: errs.append(f"title {len(t)}")
    if ":" in t: errs.append("colon")
    if rep: errs.append(f"repeat {rep}")
    if len(x["tags"])!=13: errs.append(f"tags {len(x['tags'])}")
    long=[g for g in x["tags"] if len(g)>20]
    if long: errs.append(f"long {long}")
    if len(set(x["tags"]))!=13: errs.append("dup tag")
    print(("OK " if not errs else "ERR ")+x["slug"], len(t), errs); ok&=not errs
sys.exit(0 if ok else 1)
