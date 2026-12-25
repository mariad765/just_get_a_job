"""Verificare opțională cu Playwright, după docker compose up."""
import os


def verifica():
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
        for width, role in [(1366,'back'), (375,'front')]:
            page = browser.new_page(viewport=dict(width=width,height=820))
            page.set_default_timeout(4000)
            page.goto('http://127.0.0.1:'+os.getenv('PORT','8765'))
            page.click('#'+role)
            page.fill('#cv','fără potrivire')
            page.click('#start')
            page.wait_for_selector('#err:not(:empty)')
            page.click('#sample')
            page.click('#start')
            page.wait_for_selector('#q')
            assert ('index' if role=='back' else 'formular') in page.inner_text('#q')
            page.click('#send')
            page.wait_for_selector('#err:not(:empty)')
            for i in range(3):
                page.wait_for_selector(f'#step:has-text("{i+1} din 3")')
                page.fill('#answer', '<b>răspuns fictiv</b>')
                page.click('#send')
                if i == 0:
                    page.wait_for_selector('#step:has-text("2 din 3")')
                    page.reload()
            page.wait_for_selector('#cards article')
            assert page.locator('article').count()==3
            assert page.inner_text('article:first-child p:first-of-type')=='<b>răspuns fictiv</b>'
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
            page.click('#again')
            page.click('#start')
            page.once('dialog', lambda d:d.accept())
            page.click('#stop')
            page.wait_for_selector('#end:has-text("abandonat")')
            print(width,role,'OK')
            page.close()
        browser.close()


if __name__ == '__main__':
    verifica()
