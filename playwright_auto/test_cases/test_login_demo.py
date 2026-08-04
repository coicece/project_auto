import re
import pytest
from playwright.sync_api import expect

from playwright_auto.pages.login_page import LoginPage
from playwright_auto.common.read_data import read_yaml
from playwright_auto.common.path_utils import get_data_path


login_success_data = read_yaml(get_data_path("login_page", "login_success.yaml"))
login_failure_data = read_yaml(get_data_path("login_page", "login_failure.yaml"))

@pytest.mark.parametrize(
    "data",
    login_success_data,
    ids=[case["case_name"] for case in login_success_data]
)
def test_login_demo(page, data):
    login_page = LoginPage(page)

    login_page.open()
    login_page.login(data["username"], data["password"])

    expect(page).to_have_url(re.compile(f".*{data['expect']}.*"))

@pytest.mark.parametrize(
    "data",
    login_failure_data,
    ids=[case["case_name"] for case in login_failure_data]
)
def test_login_failure(login_page_once, data):
    login_page = LoginPage(login_page_once)
    login_page.open()
    login_page.login(data["username"], data["password"])
    error_text = login_page.get_error_msg(data["expected_errors"])
    assert any(msg in error_text for msg in data["expected_errors"]), (
        f"登录失败提示不符合预期，实际提示为: {error_text}"
    )