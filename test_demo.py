from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as pw:
    browser=pw.chromium.launch()
    for width in [1360,390]:
        p=browser.new_page(viewport={'width':width,'height':960})
        errors=[]
        p.on('pageerror',lambda e: errors.append(str(e)))
        p.goto(Path('index.html').resolve().as_uri())
        if width>850:p.screenshot(path='preview.png',full_page=True)
        for i in range(12):
            if width>850:p.locator('nav button').nth(i).click()
            else:p.select_option('#picker',str(i))
            p.wait_for_function("n=>document.querySelector('#category').textContent.startsWith(n)",arg=f'{i+1:02}',timeout=2000)
            p.click('#run')
            assert p.locator('dd').count() and p.inner_text('#status')!='Check input',(i,p.inner_text('#results'))
            assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),i
            if i==0:
                assert '$5,000' in p.inner_text('#results')
                p.fill('#field0','Limit: 80000')
                p.click('#run')
                assert p.inner_text('#status')=='Amounts match'
            if i==1:assert 'REJECT' in p.inner_text('#results')
            p.click('#reset')
        assert not errors,errors
        print(width,'passed')
    browser.close()
