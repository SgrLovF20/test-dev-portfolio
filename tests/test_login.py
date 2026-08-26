import pytest
from pages.login_page import LoginPage

# SauceDemo 给的官方测试账号
VALID_USER = "standard_user"
PASSWORD = "secret_sauce"

@pytest.mark.login
def test_login_success(page):
    """登录成功：登录后网址里应该出现 inventory（商品列表页）"""
    login_page = LoginPage(page)
    login_page.login(VALID_USER, PASSWORD)
    assert "inventory" in page.url

@pytest.mark.login
def test_login_wrong_password(page):
    """登录失败：密码错误时页面应该显示 Epic sadface 错误提示"""
    login_page = LoginPage(page)
    login_page.login(VALID_USER, "wrong_password")
    assert "Epic sadface" in login_page.get_error_text()
