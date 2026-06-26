import pytest
import sys
from pathlib import Path
import yaml
from ..web_keys.keys import WebKeys

from selenium.webdriver.common.by import By

#冒烟测试登录功能
class TestLogin:
    @pytest.fixture
    def driver(self):
        #每个测试用例独立的浏览器实例
        web = WebKeys('Chrome')
        print("🔵开始创建浏览器...")
        web.open('https://wbtest.jkoffer.com/')
        print("🔵浏览器已打开，准备交给测试用例")
        yield web
        #以下为fixture后置
        web.quit()
        print("🔵浏览器已关闭")
    #冒烟测试登录功能
    #注意引用数据yaml文件中的open方法的相对路径是相对运行时路径的
    @pytest.mark.parametrize('data',yaml.safe_load(stream=open('./auto/test_data/login.yaml','r',encoding='utf-8')))
    def test_valid_login(self, driver,data):
        print("\n🟢 测试用例开始执行")
        # 输入账号密码
        driver.input(By.XPATH, value=data['accber']['value'], text=data['accber']['txt'])
        driver.input(By.XPATH, value=data['pwd']['value'], text=data['pwd']['txt'])
        # 自动处理验证码并登录
        result = driver.complete_verification(
            code_xpath=data['code']['value'],
            input_xpath=data['code-input']['value'],
            login_xpath=data['login-button']['value']
        )
        print("🟢 测试用例执行结束")
        # 断言
        assert "index" in driver.driver.current_url, "仍在登录页，登录失败" f"登录后URL不正确，当前URL: {driver.driver.current_url}"
        print("✅ 登录测试通过")
#新功能


