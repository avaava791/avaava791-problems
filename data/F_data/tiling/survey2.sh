#!/bin/bash
# piece name, cells
declare -A P
P[L4]="0 0 1 0 2 0 2 1"; P[S4]="0 0 0 1 1 1 1 2"; P[L3]="0 0 1 0 1 1"; P[T4]="0 0 0 1 0 2 1 1"
P[X5]="0 1 1 0 1 1 1 2 2 1"; P[Y5]="0 0 1 0 2 0 3 0 1 1"; P[P5]="0 0 0 1 1 0 1 1 2 0"; P[W5]="0 0 1 0 1 1 2 1 2 2"
P[N5]="0 0 1 0 1 1 2 1 3 1"; P[F5]="0 1 0 2 1 0 1 1 2 1"; P[U5]="0 0 0 2 1 0 1 1 1 2"; P[V5]="0 0 1 0 2 0 2 1 2 2"
P[Z5]="0 0 0 1 1 1 2 1 2 2"; P[T5]="0 0 0 1 0 2 1 1 2 1"; P[L5]="0 0 1 0 2 0 3 0 3 1"
name=$1; M=$2; MAXC=$3; k=$(( $(echo ${P[$name]} | wc -w) / 2 ))
echo "$name"
for m in $(seq 1 $M); do line=$(printf "%2d " $m)
 for n in $(seq 1 $M); do
  if [ $n -lt $m ]; then line="$line "; continue; fi
  if [ $(( m*n % k )) -ne 0 ]; then line="$line."; continue; fi
  if [ $(( m*n )) -gt $MAXC ]; then line="$line-"; continue; fi
  r=$(timeout 8 ./dlx $m $n ${P[$name]} | awk '{print $3}'); [ -z "$r" ] && r='?'
  line="$line$r"
 done; echo "$line"; done
