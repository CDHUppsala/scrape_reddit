# Description

This folder is a modified version of the [Yars](https://github.com/datavorous/yars) folder that aims at reproducable captation of data from Reddit.

The overall goal is to download data from the following subreddit:
https://www.reddit.com/r/Blacklibrary/

Reddit more and more restrains access to [data collection for researchers](https://www.reddit.com/r/redditdev/comments/1qq614s/reddit_api_access_request_for_academic_researchers/). And greedy collection of data is not without raising questions of ethics. Thus this method does not rely on API key, is limited to most interesting posts and is semi manual. It is suitable for researchers with targeted research over reddit that know how to sort out and limitate the amount of useful data intake for their project.

This scrapping method is *not* entirely automated. It can be time consuming (manual search on reddit) thus we do not recommand it for more than a 100 search on your subreddit. In our example this resulted in the collect of ~80 000 comments.

# Pre-requisits (Semi-manual)
- Make a list of the search terms you are interested in within your subreddit. For instance [Horus_heresy_searches.txt](Horus_heresy_searches.txt)
- Search each term within your subreddit don't forget to put quotes for multiple term search such as "Age of darkness". 
- Make sure you trigger the option "sort by comment counts" before the scroll and export of all the links.
- Then scroll all the way down to make sure all the post appear. To scroll the page manually all the way down, there exists scroll add ons for browser. We used hard coded xdotool terminal code [scroll_links.sh](example/autoscroll_linkextractor/scroll_links.sh) to automate it.
- Then extract all the links containing "Blacklibrary/comments/". To do so we used the add on [link extractor](https://link-extractor.cssnr.com/)
- Save the result into a txt file such as [The_burden_of_loyalty.txt](example/autoscroll_linkextractor/The_burden_of_loyalty.txt).

Then run the script [fetch_post.py](example/fetch_post.py)

# Usage

```bash
cd path/to/reddit_scraper
#Initiate your environment (only run the first time)
python3 -m venv .env
source .env/bin/activate 
pip install -r requirements.txt
#activate your environment
source .env/bin/activate
cd example
python fetch_post.py <term>
python anonymise.py <term>
#check that data and anonymisation was done correctly
rm data/<term>.json #make sure to remove the downloaded original once anonymisation done.
```
Your working environement will be in the "example" folder.
Example:
```
cd example
python fetch_post.py The_burden_of_loyalty
```


The output will be data/new_<term>.json

If the scraping broke add the last link you will see in your terminal to the <term>.log.txt it will skip it. Then remove the "new_" part to the data/new_<term>.json and rerun 
```bash 
python fetch_post.py <term>
```
If everything went fine remove the "new_" part in the name.
Then still in the example folder run
```bash 
python anonymise.py <term>
```
If everything looks fine finally run
```bash
rm data/<term>.json
```

# Extra
Some automation scripts are there to help running the procedure in a more systematic way:
[run_scrape.sh](example/run_scrape.sh) and [all.sh](example/all.sh)
Make sure to adapt them to your case.



## Authors
* Marie Dubremetz (Engineer at CDHU Uppsala University, developper and main technical support of this project) github: @mardub1635 gitlab: @mardub For technical questions: marie.dubremetz@abm.uu.se
 or mardubr-github@yahoo.fr . www.mariedubremetz.com
* Karl Berglund (Researcher at Department of Literature and Rhetoric of Uppsala University) project director and initiator of this project.
 Project operated under the frame of Center for Digital Humanities Uppsala, make sure to cite both the authors and the center when mentioning it.
 
 =======
Project operated under the frame of Center for Digital Humanities Uppsala.
![CDHU logo](uu_logo.png)


