from os.path import pathsep

import pytest
import allure
from selenium_auto.common.read_data import read_yaml
#引入路径工具
from selenium_auto.common.path_utils import get_data_path
#引入POM登录封装
from selenium_auto.POM.login_page import LoginPage
login_success_data = read_yaml(get_data_path("login_page", "login_success.yaml"))
login_failure_data = read_yaml(get_data_path("login_page", "login_failure.yaml"))
login_empty_data= read_yaml(get_data_path("login_page","login_empty.yaml"))
#冒烟测试登录功能
@allure.epic("Web 自动化测试")
@allure.feature("登录模块")
class TestLogin:
    #给测试用例加 story 和 title
    @allure.story("正确账号密码登录")
    @allure.title("{data[case_name]}")
    #赋予该用例严重级别
    @allure.severity(allure.severity_level.CRITICAL)
    #冒烟测试登录功能
    @pytest.mark.smoke
    #注意引用数据yaml文件中的open方法的相对路径是相对运行时路径的
    @pytest.mark.parametrize(
        "data",
        login_success_data,
        ids=[case["case_name"]for case in login_success_data])
    def test_login_success(self, driver,data):
        print("\n🟢 测试用例开始执行")
        #实例化类对象（否则解析不出login_page）
        login_page=LoginPage(driver)
        #调用登录流程函数
        with allure.step("输入正确账号密码并登录"):
            login_page.login(data["username"], data["password"])

        with allure.step("断言登录成功后进入首页"):
            assert login_page.is_url_contain(data["expect"]), (
                f"登录失败，当前URL为: {driver.driver.current_url}"
            )

    # 赋予该用例严重级别
    @allure.severity(allure.severity_level.CRITICAL)
    #给测试用例加 story 和 title
    @allure.story("账号密码登录非空校验")
    @allure.title("{data[case_name]}")
    @pytest.mark.parametrize(
        "data",
        login_failure_data,
        ids=[case["case_name"] for case in login_failure_data]
    )
    def test_login_failure(self, class_driver, data):
        print("\n🟢 测试用例开始执行")
        class_driver.open("http://39.101.122.147:3000/user/login")
        login_page = LoginPage(class_driver)
        with allure.step("输入错误账号密码并提交登录"):
          login_page.login(
                data["username"],
                data["password"],
                expected_error_text=data["expected_errors"]
          )
        with allure.step("断言出现预期登录失败提示"):
            error_text = login_page.get_error_msg()
            assert any(msg in error_text for msg in data["expected_errors"]), (
                f"错误账号密码登录失败校验未通过，实际提示为: {error_text}"
            )

        # 赋予该用例严重级别
    @allure.severity(allure.severity_level.CRITICAL)
    # 给测试用例加 story 和 title
    @allure.story("账号密码登录非空校验")
    @allure.title("{data[case_name]}")
    @pytest.mark.parametrize(
        "data",
        login_empty_data,
        ids=[case["case_name"] for case in login_empty_data]
    )
    def test_login_empty(self, class_driver, data):
        class_driver.open("http://39.101.122.147:3000/user/login")
        login_page = LoginPage(class_driver)
        with allure.step("输入账号密码并提交登录"):
            login_page.login(data["username"], data["password"])

        with allure.step("断言出现预期非空校验提示"):
            expected_errors = data["expected_errors"]

            #通过yaml中的expect_errors中字段名称来分支不同空校验
            if "username" in expected_errors:
                username_msg = login_page.get_username_empty_msg()
                assert expected_errors["username"] in username_msg, (
                    f"账号非空提示不正确，预期包含: {expected_errors['username']}，实际: {username_msg}"
                )

            if "password" in expected_errors:
                password_msg = login_page.get_password_empty_msg()
                assert expected_errors["password"] in password_msg, (
                    f"密码非空提示不正确，预期包含: {expected_errors['password']}，实际: {password_msg}"
                )
