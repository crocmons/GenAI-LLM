import requests
import time
from fake_useragent import UserAgent
import random

# Flipkart URL to scrape
url = "https://www.amazon.com/s?k=latops&dc&crid=LAE6WP85Z64E&sprefix=latops%2Caps%2C581&ref=a9_asc_1"

# Setup session
session = requests.Session()

# Headers with random User-Agent to mimic a real browser
headers = {
    'User-Agent': UserAgent().random,
    'Accept-Language': 'en-US, en; q=0.9',
    'Accept-Encoding': 'gzip, deflate, br',
    'Connection': 'keep-alive',
    'Referer': 'https://www.google.com'
}

# bright data Proxy credentials
# host = "brd.superproxy.io:22225"
# username = "brd-customer-hl_9b73851c-zone-datacenter_proxy1"
# password = "39u7lu6ofo25"

# # Proxy URL configuration (without session ID)
# proxy_url = f'http://{username}:{password}@{host}'

# Data impulse Proxy settings for both HTTP and HTTPS
proxy_auth = "6f8497712fc0599bbf8e:ba18922ca4ba8c68@gw.dataimpulse.com:823"
proxies = {
     "http": f'http://{proxy_auth}',
     "https": f'https://{proxy_auth}'
}

# Introduce a delay to avoid rate limiting
time.sleep(3)  # Random delay between 5 to 10 seconds


response = session.get(url, proxies=proxies, headers=headers)
    
    # Save response HTML to a file
with open("file.html", "w", encoding="utf-8") as f:
        f.write(response.text)
print("Request Successful, HTML Saved")
