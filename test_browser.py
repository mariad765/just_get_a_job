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
        source = browser.new_page()
        page = browser.new_page(viewport=dict(width=375,height=820))
        page.set_default_timeout(5000)
        page.goto('http://127.0.0.1:'+os.getenv('PORT','8765'))
        def upload(blob):
            page.set_input_files('#pdf',dict(name='CV.pdf',mimeType='application/pdf',buffer=blob))
        for blob in [b'abc',source.pdf(),b' '*2097153]:
            upload(blob)
            page.wait_for_selector('#err:not(:empty)')
            assert page.input_value('#cv') == ''
        source.set_content('<p>CV fictiv · Ana · HTML CSS</p>')
        upload(source.pdf())
        page.wait_for_selector('#pdfstatus:has-text("extrase")')
        assert page.input_value('#cv') == 'CSS, HTML'
        page.click('#front')
        page.select_option('#nivel','Senior')
        page.select_option('#tip','Part-time')
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
        page.click('#start')
        page.wait_for_selector('#q:has-text("dialog")')
        page.reload()
        page.wait_for_selector('#headline:has-text("Senior")')
        assert 'Part-time' in page.inner_text('#intro')
        for i in [1,2]:
            page.fill('#answer','test')
            page.click('#send')
            page.wait_for_selector(f'#step:has-text("{i+1} din 3")')
        assert 'programe diferite' in page.inner_text('#q')
        print('PDF, profil și reîncărcare OK')
        browser.close()


if __name__ == '__main__':
    verifica()
