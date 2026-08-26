import pytest
from playwright.sync_api import sync_playwright

# 被测网站地址（SauceDemo 是专门给测试练手用的公开电商 demo 站）
BASE_URL = "https://www.saucedemo.com"

@pytest.fixture(scope="session")
def browser():
    """整个测试会话只开一次浏览器，省时间"""
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)  # headless=True 表示不弹窗口
        yield browser
        browser.close()

@pytest.fixture
def page(browser):
    """每个测试用例单独开一个干净的页面"""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()

@pytest.fixture
def base_url():
    return BASE_URL
