#!/bin/bash
# usage: oq.sh "query"
gh api -X GET search/code -f q="$1" -H 'Accept: application/vnd.github.text-match+json' --jq '.total_count, (.items[:8][]|.repository.full_name+" "+.path+" :: "+([.text_matches[]?.fragment]|join(" || ")|gsub("\n";" ")|.[0:900]))' 2>&1 | head -20
