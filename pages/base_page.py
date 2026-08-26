class BasePage:
    """所有页面类的父类，放各个页面通用的操作"""

    def __init__(self, page):
        self.page = page

    def goto(self, url):
        """打开指定网址"""
        self.page.goto(url)

    def get_title(self):
        """获取当前页面标题"""
        return self.page.title()
