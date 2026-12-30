"""Offline browser tests by vbqu."""
import io
import json
import os
import zipfile
from pathlib import Path
from PIL import Image
from playwright.sync_api import sync_playwright


def download(selector):
    with page.expect_download() as job:
        page.click(selector)
    return job.value.path().read_bytes()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
    page = browser.new_page(offline=True, viewport={'width': 1230, 'height': 950})
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.set_default_timeout(4000)
    page.goto(Path(__file__).with_name('index.html').resolve().as_uri())
    assert not errors, errors
    if os.getenv('SCREENSHOT'):
        page.screenshot(path='preview.png', full_page=True)
    page.set_viewport_size({'width': 360, 'height': 800})
    assert page.evaluate('document.body.scrollWidth <= innerWidth')

    assert page.is_enabled('#save'), page.inner_text('#msg')
    original = download('#save')
    assert original
    assert original.decode() == page.input_value('#out')
    page.fill('#w','3')
    page.fill('#h','3')
    page.check('#fill')
    assert sum(int(x.split(',')[-1]) for x in page.input_value('#out').splitlines()[1:])==9
    page.fill('#w','0')
    assert page.is_disabled('#save')
    page.click('#reset')
    assert page.is_enabled('#save')
    assert not errors, errors
    browser.close()
    print('Checks passed')
