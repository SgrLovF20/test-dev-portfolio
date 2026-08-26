import pytest

@pytest.mark.smoke
def test_page_title(page, base_url):
    """冒烟测试：打开首页，断言标题里包含 Swag Labs"""
    page.goto(base_url)
    assert "Swag Labs" in page.title()
