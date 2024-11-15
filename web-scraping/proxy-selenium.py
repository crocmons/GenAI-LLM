from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By

proxy_auth = "6f8497712fc0599bbf8e:ba18922ca4ba8c68"
proxy_url = "gw.dataimpulse.com:823"

options = webdriver.ChromeOptions()
options.add_argument(f"--proxy-server=http://{proxy_auth}@{proxy_url}")

driver = webdriver.Chrome()
driver.get("http://www.python.org")
assert "Python" in driver.title
elem = driver.find_element(By.NAME, "q")
elem.clear()
elem.send_keys("pycon")
elem.send_keys(Keys.RETURN)
e = driver.find_elements(By.TAG_NAME, "h3")

st = ""
for item in e:
    print(item.text)
    st += f"{item.text}\n"


with open("output.csv", "w", encoding="utf-8") as f:
    f.write(st)


assert "No Results Found" not in driver.page_source
# driver.close()
a = input()
