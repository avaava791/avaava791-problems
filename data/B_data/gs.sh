#!/bin/bash
# usage: gs.sh "query"
q="$1"
gh api -X GET search/code -f q="$q" -f per_page=8 -H 'Accept: application/vnd.github.text-match+json' 2>&1 | python3 -c '
import sys,json
d=sys.stdin.read()
try:
  j=json.loads(d)
except Exception:
  print("ERR",d[:300]); sys.exit()
if "total_count" not in j: print("ERR",d[:300]); sys.exit()
print("total",j["total_count"])
for it in j["items"][:8]:
  fr=" | ".join(m["fragment"].replace("\n"," ")[:160] for m in it.get("text_matches",[])[:2])
  print("-",it["repository"]["full_name"],it["path"],"::",fr)
'
sleep 6
