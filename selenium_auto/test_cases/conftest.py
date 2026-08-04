import pytest
from selenium_auto.web_keys.keys import WebKeys
import allure
@pytest.fixture
def driver():
    # 每个测试用例独立的浏览器实例
    print("🔵开始创建浏览器...")
    web = WebKeys('Chrome')
    web.open('http://39.101.122.147:3000/user/login')
    print("🔵浏览器已打开，准备交给测试用例")
    yield web
    # 以下为fixture后置
    web.quit()
    print("🔵浏览器已关闭")
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")or item.funcargs.get("class_driver")
        if driver:
            allure.attach(
                driver.driver.get_screenshot_as_png(),
                name="失败截图",
                attachment_type=allure.attachment_type.PNG
            )
@pytest.fixture(scope="class")
def class_driver():
    print("🔵开始创建浏览器...")
    web = WebKeys("Chrome")
    web.open('http://39.101.122.147:3000/user/login')
    print("🔵浏览器已打开")
    try:
        yield web
    finally:
        web.quit()
        print("🔵浏览器已关闭")