#!/bin/sh
# Writes a small RadarBox status file for the dashboard every 30 seconds.
# rbfeeder only reports what it uploads in its log, which only root can read,
# so this runs inside the dashboard container and passes on just the numbers.

LOG=/rblog/rbfeeder.log
OUT_DIR=/run/feed-status
OUT=$OUT_DIR/radarbox.json

mkdir -p "$OUT_DIR"
last_total=""
last_change=""

while true; do
    now=$(date +%s)
    line=$(grep 'Packets sent in the last' "$LOG" 2>/dev/null | tail -n 1)
    # "... Packets sent in the last 60 seconds: 586, Total packets sent since startup: 22860"
    packets=$(echo "$line" | sed -n 's/.*seconds: \([0-9]*\),.*/\1/p')
    total=$(echo "$line" | sed -n 's/.*startup: \([0-9]*\).*/\1/p')

    # rbfeeder adds a stats line every 60 seconds. If the total stops
    # going up, nothing is reaching RadarBox.
    if [ -n "$total" ] && [ "$total" != "$last_total" ]; then
        if [ -n "$last_total" ]; then
            last_change=$now
        fi
        last_total=$total
    fi

    if [ -n "$last_change" ]; then
        age=$((now - last_change))
    else
        age=null
    fi

    printf '{"packets_last_minute":%s,"seconds_since_upload":%s}\n' \
        "${packets:-null}" "$age" > "$OUT.tmp" && mv "$OUT.tmp" "$OUT"
    sleep 30
done
