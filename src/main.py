from playwright.sync_api import Playwright, sync_playwright, expect
import time as t
from bs4 import BeautifulSoup

def run(playwright: Playwright) -> None:
    
    browser = playwright.chromium.launch(channel="chrome", headless=False)
    context = browser.new_context()
    page = context.new_page()
    page.goto("https://torob.com/")
    page.locator(".jsx-836099932.Home_desktop_logo__zt_Ae").click()
    page.get_by_test_id("search-query").click()
    page.get_by_test_id("search-query").fill("لپ تاپ ایسوز")
    page.get_by_test_id("search-query").press("Enter")

    page.mouse.wheel(0,500)
    t.sleep(2)

    page.mouse.wheel(0,500)
    t.sleep(2)

    page.mouse.wheel(0,500)
    t.sleep(2)

    page.mouse.wheel(0,500)
    t.sleep(2)

    page.mouse.wheel(0,500)
    t.sleep(2)
    

    p=page.locator('div.browse_leftContainer__6G7hc')

    # p=page.locator('div.ProductCard_desktop_card__SV3LG')

    p.wait_for(state="visible", timeout=10000)

    #print(p.inner_html())

    for i in range(p.count()):
        item=p.nth(i)
        soup=BeautifulSoup(item.inner_html(),"html.parser")
        
        title=soup.select('h2.ProductCard_desktop_product-name__JwqeK')
        

        
        for i in range(len(title)):
            # f=title[i].get_text().split('|')
            # print(type(f)) mohem joda kardan 
            img=soup.find('img',attrs={'alt' : title[i].get_text()})
            print(img.get('src'))
            print(f'{i+1}.{title[i].get_text()}')






    # ---------------------
    page.pause()

with sync_playwright() as playwright:
    run(playwright)
