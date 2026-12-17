"""JSON Schema inferer."""
def infer(value):
    if isinstance(value,dict):
        return {"type":"object","properties":{k:infer(v) for k,v in value.items()},"required":sorted(value)}
    if isinstance(value,list):
        return {"type":"array","items":merge([infer(v) for v in value]) if value else {}}
    if isinstance(value,bool): return {"type":"boolean"}
    if isinstance(value,int): return {"type":"integer"}
    if isinstance(value,float): return {"type":"number"}
    if value is None: return {"type":"null"}
    return {"type":"string"}
def merge(schemas):
    if not schemas: return {}
    if all(s.get("type")=="object" for s in schemas):
        keys=set().union(*[s["properties"] for s in schemas])
        props={k:merge([s["properties"][k] for s in schemas if k in s["properties"]]) for k in sorted(keys)}
        req=sorted(set.intersection(*[set(s["required"]) for s in schemas])) if schemas else []
        return {"type":"object","properties":props,"required":req}
    types=sorted({s.get("type","") for s in schemas})
    return {"type":types[0] if len(types)==1 else types}
def demo():
    import json
    samples=[{"name":"Shabd","age":16,"tags":["ai","python"]},{"name":"Ritik","tags":[],"city":"Sagwara"}]
    print(json.dumps(merge([infer(s) for s in samples]),indent=2))
if __name__=="__main__": demo()
