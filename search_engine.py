#!/usr/bin/python3
import argparse, time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# Parse arguments
parser = argparse.ArgumentParser(description='Google-dork by using selenium')
parser.add_argument('-w', metavar='wildcard', dest='wildcard', help='path to wildcards file')
parser.add_argument('-n', metavar='name', dest='name', help='where to save results')
args = parser.parse_args()

if not args.wildcard or not args.name:
    print('usage: ./search_engine.py [-h] [-w wildcard] [-n filename]')
    exit()

# Start with Selenium
options = Options()
options.add_argument("--headless=new")
driver = webdriver.Chrome()

driver.get(f"https://www.google.com")
element = WebDriverWait(driver, 86400).until(
	EC.presence_of_element_located((By.ID, "APjFqb"))
)

with open(args.wildcard,'r') as f:
	for domain in f.readlines():
		search = driver.find_element(By.XPATH, '//*[@id="APjFqb"]')
		search.clear()
		search.send_keys(f"site:{domain}")

		element = WebDriverWait(driver, 86400).until(
			EC.presence_of_element_located((By.ID, "APjFqb"))
		)
		while True:
			try:
				initial_scroll_position = driver.execute_script("return window.scrollY;")
				more_results_button = WebDriverWait(driver, 5).until(
					EC.presence_of_element_located((By.XPATH, '//*[@id="botstuff"]/div/div[3]/div[4]/a[1]'))
				)
				driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
				time.sleep(3)
				updated_scroll_position = driver.execute_script("return window.scrollY;")

				if initial_scroll_position == updated_scroll_position:
					more_results_button.click()
			except:
				results = driver.execute_script("return [...document.querySelectorAll('div.yuRUbf > div span a')].map(a => a.href)")
				with open(args.name,'a') as g:
					for result in results:
						g.write(result)
						g.write('\n')
				break

		# time.sleep(5)
		# try:
		# 	while True:
		# 			results = driver.execute_script("return [...document.querySelectorAll('div.yuRUbf > div span a')].map(a => a.href)")
		# 			time.sleep(3)
		# 			with open(args.name,'a') as g:
		# 				for result in results:
		# 					g.write(result)
		# 					g.write('\n')
		# 			element = WebDriverWait(driver, 86400).until(
		# 				EC.presence_of_element_located((By.ID, "APjFqb"))
		# 			)
		# 			driver.execute_script("document.location=document.querySelectorAll('a#pnnext')[0].href")
		# except:
		# 	continue