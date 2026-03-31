save_dir = "ai/webpages" # 页面保存目录，改为你的目录

from selenium import webdriver
from bs4 import BeautifulSoup
import os

options = webdriver.ChromeOptions()
options.add_experimental_option('excludeSwitches', ['enable-logging'])
driver = webdriver.Chrome(options=options)

os.makedirs(save_dir,exist_ok=True)

while True:
    fileName = input("输入文件名，下载当前页面HTML：")
    html = driver.page_source
    soup = BeautifulSoup(html, 'lxml')
    pretty_html = soup.prettify()

    filePath = os.path.join(save_dir, fileName+".html")
    with open(filePath, "w", encoding="utf-8") as f:
        f.write(pretty_html)

    print(f"HTML 已保存为 {filePath}")