from selenium.webdriver.common.by import By

class LoginPage:
    username_input=(By.XPATH,"//input[@placeholder='请输入用户名']")
    password_input=(By.XPATH,"//input[@placeholder='请输入密码']")
    # code_img = (By.XPATH, "//div[@class='login-code']//img[@class='login-code-img']")
    # code_input = (By.XPATH, "//input[@placeholder='验证码']")
    login_button = (By.XPATH, "//button[@class='login-button ant-btn ant-btn-primary ant-btn-lg']")
    error_msg = (By.XPATH, "//div[contains(@class, 'ant-notification-notice-description')" "and(contains(text(),'不存在')or contains(text(),'密码不正确'))]")
    username_empty=(By.XPATH,"//div[contains(@class, 'ant-form-explain')" "and(contains(text(),'请输入用户名'))]")
    password_empty=(By.XPATH,"//div[contains(@class, 'ant-form-explain')" "and(contains(text(),'请输入密码'))]")
    #初始化
    def __init__(self,driver):
        self.driver=driver

    #输入账号
    def input_username(self,username):
        self.driver.input(*self.username_input,text=username)

    #输入密码
    def input_password(self,password):
        self.driver.input(*self.password_input,text=password)

    #点击登录按钮
    def click_login(self):
        self.driver.click(*self.login_button)

    #登录整个流程打包
    def login(self, username, password,expect_success=True,expected_error_text=None):

        self.input_username(username)
        self.input_password(password)
        self.click_login()
     
        #JKOffer验证码登录遗留模块
        # return self.driver.complete_verification(
        #     code_xpath=self.code_img[1],
        #     input_xpath=self.code_input[1],
        #     login_xpath=self.login_button[1],
        #     expect_success =expect_success,
        #     error_xpath = self.error_msg[1],
        #     expected_error_text = expected_error_text
        # )
    #获取错误弹窗信息
    def get_error_msg(self):
        return self.driver.get_text(*self.error_msg)

    #获取用户名空校验提示信息
    def get_username_empty_msg(self):
        return self.driver.get_text(*self.username_empty)

    # 获取用户名空校验提示信息
    def get_password_empty_msg(self):
        return self.driver.get_text(*self.password_empty)

    #判断登录是否成功
    def is_url_contain(self,expect):
        return self.driver.wait_url_contains(expect)
