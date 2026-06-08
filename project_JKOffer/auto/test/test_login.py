import pytest
import sys
from pathlib import Path
from ..web_keys.keys import WebKeys

from selenium.webdriver.common.by import By

#冒烟测试登录功能
class TestLogin:
    @pytest.fixture
    def driver(self):
        #每个测试用例独立的浏览器实例
        web = WebKeys('Chrome')
        web.open('https://wbtest.jkoffer.com/')
        yield web
        web.quit()

    def test_valid_login(self, driver):
        # 输入账号密码
        driver.input(By.XPATH, "//input[@placeholder='账号']", text='guohouyong')
        driver.input(By.XPATH, "//input[@placeholder='密码']", text='123456@asd')
        # 自动处理验证码并登录
        result = driver.complete_verification(
            code_xpath="//div[@class='login-code']//img[@class='login-code-img']",
            input_xpath="//input[@placeholder='验证码']",
            login_xpath="//button[@class='el-button btncls el-button--primary el-button--medium']"
        )
        # 断言
        assert result == True, "验证码识别或登录失败"
        assert "login" not in driver.driver.current_url, "仍在登录页，登录失败"
        print("✅ 登录测试通过")
