#!/usr/bin/env python3
"""Format, validate, minify and query JSON locally — offline, EN/AR."""
import json, sys
def load(text):
    try: return json.loads(text)
    except json.JSONDecodeError as e:
        raise ValueError(f"invalid JSON at line {e.lineno} column {e.colno}: {e.msg}") from e
def format_json(text, indent=2, sort_keys=False):
    return json.dumps(load(text), indent=indent, sort_keys=sort_keys, ensure_ascii=False)
def minify_json(text):
    return json.dumps(load(text), separators=(",",":"), ensure_ascii=False)
def query(text, path):
    cur=load(text)
    if path in ("","."): return cur
    for part in path.strip(".").split("."):
        if isinstance(cur,dict) and part in cur: cur=cur[part]
        elif isinstance(cur,list) and part.lstrip("-").isdigit() and -len(cur)<=int(part)<len(cur): cur=cur[int(part)]
        else: raise ValueError(f"path not found: {path} (missing {part!r})")
    return cur
def stats(text):
    data=load(text)
    def walk(x):
        if isinstance(x,dict): return 1+sum(walk(v) for v in x.values())
        if isinstance(x,list): return 1+sum(walk(v) for v in x)
        return 1
    return {"type":type(data).__name__,"nodes":walk(data),
            "keys":len(data) if isinstance(data,dict) else None,
            "items":len(data) if isinstance(data,list) else None}
def main(argv):
    if len(argv)<2:
        print("usage: json_toolkit.py format|minify|check|stats [file]  |  query <path> [file]"); return 2
    cmd=argv[1]; rest=argv[2:]
    path=None
    if cmd=="query":
        if not rest: print("query needs a path, e.g. user.name"); return 2
        path,rest=rest[0],rest[1:]
    text=open(rest[0],encoding="utf-8").read() if rest else sys.stdin.read()
    try:
        if cmd=="format": print(format_json(text))
        elif cmd=="minify": print(minify_json(text))
        elif cmd=="check": load(text); print("valid JSON | JSON سليم")
        elif cmd=="stats": print(json.dumps(stats(text),ensure_ascii=False))
        elif cmd=="query": print(json.dumps(query(text,path),ensure_ascii=False,indent=2))
        else: print(f"unknown command: {cmd}",file=sys.stderr); return 2
    except (ValueError,OSError) as e:
        print(f"error: {e}",file=sys.stderr); return 1
    return 0
if __name__=="__main__": raise SystemExit(main(sys.argv))
