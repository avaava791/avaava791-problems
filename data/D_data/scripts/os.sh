#!/bin/bash
R='repo:africamonkey/OEIS-Spider repo:archmageirvine/joeis repo:Anon52MI4/oeis-alien repo:gfis/OEIS-prog'
gh api -X GET search/code -f q="$1 $R" -H 'Accept: application/vnd.github.text-match+json' --jq '.total_count, (.items[:6][]|.repository.full_name+" "+.path+" :: "+([.text_matches[]?.fragment]|join(" || ")|gsub("\n";" ")|.[0:500]))' 2>&1 | head -14
