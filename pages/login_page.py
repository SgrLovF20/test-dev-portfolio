from pages.base_page import BasePage

class LoginPage(BasePage):
    """登录页：把页面上的元素和操作封装成一个类（这就是 POM 页面对象模型）"""

    # 定位器：用 CSS 选择器定位页面元素，集中放在这里方便维护
    URL = "https://www.saucedemo.com/"
    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "h3[data-test='error']"

    def open(self):
        self.goto(self.URL)

    def input_username(self, username):
        self.page.fill(self.USERNAME_INPUT, username)

    def input_password(self, password):
        self.page.fill(self.PASSWORD_INPUT, password)

    def click_login(self):
        self.page.click(self.LOGIN_BUTTON)

    def login(self, username, password):
        """完整的登录动作：打开页面 -> 输入账号 -> 输入密码 -> 点登录"""
        self.open()
        self.input_username(username)
        self.input_password(password)
        self.click_login()

    def get_error_text(self):
        """获取登录失败时的错误提示文字"""
        return self.page.text_content(self.ERROR_MESSAGE)
