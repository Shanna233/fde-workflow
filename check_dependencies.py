#!/usr/bin/env python3
"""Read-only filesystem dependency inventory, no network or installation."""
import argparse
import json
import re
from pathlib import Path

def available(roots):
    found={}
    for root in roots:
        if not root.is_dir(): continue
        for file in sorted(root.glob("*/SKILL.md")):
            try:
                text=file.read_text(encoding="utf-8")
            except (OSError, UnicodeError):
                continue
            header=text.split("---",2)
            key=re.search(r'(?m)^name:\s*["\']?([a-z0-9-]+)',header[1]) if len(header)>2 and not header[0].strip() else None
            if key:
                found.setdefault(key.group(1),str(file))
    return found

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--root",action="append",type=Path,default=[],help="Extra directory containing skill subfolders; repeatable")
    p.add_argument("--only-root",action="store_true",help="Use only explicitly supplied roots (for isolated checks)")
    p.add_argument("--json",action="store_true",help="Output structured inventory")
    a=p.parse_args()
    defaults=[Path.home()/".agents/skills",Path.home()/".codex/skills",Path.home()/".claude/skills",Path.home()/".trae-cn/skills",Path.home()/".cursor/skills"]
    found=available([r.expanduser() for r in a.root]+([] if a.only_root else defaults))
    specs=json.loads(Path(__file__).with_name("dependencies.json").read_text(encoding="utf-8"))
    output=[]
    for d in specs["skills"]:
        name=d["name"]
        path=next((found[n] for n in [name]+d["aliases"] if n in found),None)
        output.append({"name":name,"status":"FOUND_FILE" if path else "NOT_FOUND_IN_SCANNED_ROOTS","path":path,"source":d["source"],"install":d["install"]})
    if a.json:
        print(json.dumps(output,ensure_ascii=False,indent=2))
    else:
        for d in output:
            print(d["status"],d["name"],d["path"] or d["source"] or "private / fallback",sep="\t")
        print(f"Found {sum(x['path'] is not None for x in output)}/{len(output)} skill files. Runtime plugin availability is not checked.")
if __name__=="__main__": main()
