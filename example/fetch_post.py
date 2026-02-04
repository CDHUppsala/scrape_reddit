import json
import os
import sys

current_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(current_dir)
src_path = os.path.join(project_root, "src")
sys.path.append(src_path)


from yars.yars import YARS
from yars.utils import display_results, download_image
#use a proxy
proxies = {"http://207.244.252.14:11379"
}
miner = YARS(proxy=proxies)

permalink = "https://www.reddit.com/r/Blacklibrary/comments/1oy0eex/just_finished_horus_rising/".split('reddit.com')[1]
post_details = miner.scrape_post_details(permalink)
if post_details:
    display_results(post_details, "POST DATA")
else:
    print("Failed to scrape post details.")
    
subreddit_posts = miner.fetch_subreddit_posts("Blacklibrary", limit=11, category="top", time_filter="week")
display_results(subreddit_posts, "EarthPorn SUBREDDIT New Posts")
