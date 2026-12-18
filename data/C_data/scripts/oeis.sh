# usage: oeis.sh 1,2,4,6   (no spaces) -> searches OEIS-Spider, loda, global
s="$1"
gh api -X GET search/code -f q="\"$s\" repo:africamonkey/OEIS-Spider" --jq '"spider total=\(.total_count)", (.items[:5][]|"  \(.path)")' 2>&1|head -6
gh api -X GET search/code -f q="\"$s\" repo:loda-lang/loda-programs" --jq '"loda total=\(.total_count)", (.items[:5][]|"  \(.path)")' 2>&1|head -6
gh api -X GET search/code -f q="\"$s\"" --jq '"global total=\(.total_count)", (.items[:5][]|"  \(.repository.full_name) \(.path)")' 2>&1|head -6
