import json
import os
import sys
import time
import random

from colorama import Fore
current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
src_path = os.path.join(project_root, "src")
sys.path.append(src_path)


from yars.yars import YARS
from yars.utils import display_results, download_image
#use a proxy
#proxies = {"http://207.244.252.14:11379"}
miner = YARS()
filename="Wolfsbane"
logfile = filename+".log.txt"
with open("autoscroll_linkextractor/"+filename+".txt", "r") as f:
    links= f.read().split("\n")[:-1]
#check if there is a log file, read it put it into a list
if os.path.exists(logfile):
    with open(logfile, "r") as f:
        logged_links = f.read().split("\n")[:-1]
else:
    logged_links = []
#permalink = "https://www.reddit.com/r/Blacklibrary/comments/1oy0eex/just_finished_horus_rising/".split('reddit.com')[1]
#open the file test.json in which we will dump all the posts details create a variable to store those json details
all_post_details = []

jsonfile = filename+".json"
new_jsonfile= "new_"+jsonfile

#check if file new_'+search_term+'_'+databasis+'.csv exists if yes return an error
if os.path.isfile(new_jsonfile):
    print(Fore.RED+"Error: did you forget to erase the old file?"+new_jsonfile)
    os._exit(1)
#dump the data from the jsonfile to the new one before starting the loop
if os.path.isfile(jsonfile):
    with open(jsonfile, "r", encoding="utf-8") as f:
        #existing_data = json.load(f)
        all_post_details = json.load(f)
    with open(new_jsonfile, "w", encoding="utf-8") as f:
        #json.dump(existing_data, f, indent=4, ensure_ascii=False)
        json.dump(all_post_details, f, indent=4, ensure_ascii=False)
else:
    all_post_details = []


for permalink in links:
    if permalink in logged_links:
        print(f"Skipping already logged link: {permalink}")
        continue
    time.sleep(random.uniform(1, 4))  # Sleep between 1 to 3 seconds to mimic human behavior
    permalink_root = permalink.split('reddit.com')[1]
    print(permalink)
    post_details = miner.scrape_post_details(permalink_root)
    all_post_details.append(post_details)
    if post_details:
        print(Fore.RED+"Saving the NEW row and doc, logging, FLUSHING, do not stop here!")

        display_results(post_details, "POST DATA")
        with open(logfile, "a") as f:
            f.write(permalink + "\n")
        #flush the data to the json file after each post details is scraped and logged, do not wait for the end of the loop to do it, we want to make sure that if the script crashes we don't lose all the data
        with open(new_jsonfile, "w", encoding="utf-8") as f:
            json.dump(all_post_details, f, indent=4, ensure_ascii=False)
        

    else:
        print("Failed to scrape post details.")