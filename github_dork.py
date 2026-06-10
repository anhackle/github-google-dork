#!/usr/bin/python3
import argparse, time, os
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

parser = argparse.ArgumentParser(description="Github-dork by using selenium")
parser.add_argument(
    "-w", metavar="wildcard", dest="wildcard", help="path to wildcards file"
)
parser.add_argument(
    "-p", metavar="payload", dest="payload", help="path to payloads file"
)
args = parser.parse_args()

if not args.wildcard or not args.payload:
    print("usage: ./github-dork.py [-h] [-w wildcard] [-p payload]")
    exit()

options = Options()
options.add_argument("--headless=new")
# driver = webdriver.Chrome(options=options)
driver = webdriver.Chrome()

driver.get("https://github.com/")

driver.add_cookie({"name": "logged_in", "domain": "github.com", "value": "yes"})

driver.add_cookie(
    {
        "name": "user_session",
        "domain": "github.com",
        "value": "",
    }
)

with open(args.wildcard, "r") as f:
    domains = f.readlines()
with open(args.payload, "r") as f:
    payloads = f.readlines()

# Create results folder
if not os.path.exists("results"):
    os.mkdir("results")

for domain in domains:
    os.mkdir(f"results/{domain.strip()}")
    with open(f"{domain.strip()}.github-dork", "a") as f:
        for payload in payloads:
            page = 1
            if payload.strip()[0] != "#":
                trufflehog_urls = []
                base_url = f"https://github.com/search?q={domain.strip()}+{payload.strip().replace(' ','+')}&type=code"
                while True:
                    # Sleep between each request
                    time.sleep(5)

                    dorking_url = f"{base_url}&p={page}"
                    driver.get(dorking_url)

                    element = WebDriverWait(driver, 86400).until(
                        EC.presence_of_element_located(
                            (By.CLASS_NAME, "Link__StyledLink-sc-14289xe-0")
                        )
                    )

                    # note this line, it may be changed in the future !!!
                    github_links = driver.execute_script(
                        "return [...document.querySelectorAll('a.Link__StyledLink-sc-14289xe-0.bsGDoj')].map(x=>x.href)"
                    )
                    if len(github_links) != 0:
                        # Full page screenshot
                        S = lambda X: driver.execute_script(
                            "return document.body.parentNode.scroll" + X
                        )
                        driver.set_window_size(768, S("Width"))
                        driver.set_window_size(1368, S("Height"))
                        driver.find_element(By.TAG_NAME, "body").screenshot(
                            f"results/{domain.strip()}/{payload.strip()}_{page}.png"
                        )

                        # Gather github links for being scanned with trufflehog
                        trufflehog_urls = trufflehog_urls + github_links
                        page = page + 1
                    else:
                        break

                # Write results to a file
                if len(trufflehog_urls) != 0:
                    f.write(domain.strip() + " " + payload.strip() + "\n")
                    f.write(" + " + base_url + "\n")
                    for url in list(set(trufflehog_urls)):
                        f.write(" - " + url + "\n")

print("github_dork.py has finished")
exit()
