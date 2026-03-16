#!/bin/bash

term=$1
python fetch_post.py "$term"
echo "Did it work? (yes/no)"
echo $term

read user_input

if [[ "$user_input" == "yes" ]]; then
    mv "data/new_$term.json" "data/$term.json"
    python anonymise.py "$term"
elif [[ "$user_input" == "no" ]]; then
    echo "Script stopped by user."
    exit 0
else
    echo "Invalid input. Please answer 'yes' or 'no'."
    exit 1
fi

