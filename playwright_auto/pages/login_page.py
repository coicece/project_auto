import re
class LoginPage:
    login_url = "http://39.101.122.147:3000/user/login"

    def __init__(self, page):
        self.page = page
        self.username_input = page.get_by_placeholder("请输入用户名")
        self.password_input = page.get_by_placeholder("请输入密码")
        self.login_button = page.locator(".login-button")
        self.error_msg = page.locator(".ant-notification-notice-description").last
    def open(self):
        self.page.goto(self.login_url)

    def input_username(self, username):
        self.username_input.fill(username)

    def input_password(self, password):
        self.password_input.fill(password)

    def click_login(self):
        self.login_button.click()

    def login(self, username, password):
        self.input_username(username)
        self.input_password(password)
        self.click_login()

    def get_error_msg(self, expected_errors):
        error_locator = self.page.locator(
            ".ant-notification-notice-description"
        ).filter(
            has_text=re.compile("|".join(expected_errors))
        )

        return error_locator.inner_text()