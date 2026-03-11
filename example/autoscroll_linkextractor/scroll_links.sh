#!/bin/bash
# Check if argument is provided
if [ $# -eq 0 ]; then
    echo "Error: No word provided. Usage: sh monscript.sh <word>"
    exit 1
fi

# Get the word from first argument
theword="$1"
echo "now copy pasting the search"
# Perform xdotool actions
xdotool mousemove 2312 223
xdotool click 1
sleep 3
xdotool click 1
xdotool click --repeat 2 1
xdotool key Delete
xdotool click 1
xdotool click --repeat 2 1
xdotool key Delete
xdotool type --delay 50 "\"$theword\""
xdotool key Return
sleep 5
echo "Making sure you have the posts classified by comment count"
xdotool mousemove 900 500
xdotool click 1
sleep 3
xdotool mousemove 1796 483
xdotool click 1
sleep 3
echo "Prout. Here your posts should be sorted by most comments count first. If not stop this script IMMEDIATELY."
xdotool mousemove 1679 1030
xdotool click 1
sleep 3
# Do 3 scrolls down with a break of 0.1 seconds between each scroll.
#xdotool click 1
for i in $(seq 1 90); do
  xdotool click 5
  sleep 0.1
  
  xdotool click 5
done
xdotool mousemove 4947 134
xdotool click 1
sleep 3
xdotool mousemove 4174 873
xdotool click 1
sleep 3
xdotool mousemove 4688 332
echo "the mouse should be on quick filter"
xdotool click 1
sleep 3
echo "now typing the filter"
xdotool type --delay 50 Blacklibrary/comments/
xdotool click 1
sleep 3
xdotool mousemove 4668 271
xdotool click 1
sleep 3
xdotool mousemove 313 276
xdotool click 1
echo "finished please export the file"
sleep 120
