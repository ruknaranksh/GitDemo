import os.path

import pytest
import report

from pytest_html.extras import extra
from selenium import webdriver
from selenium.webdriver.chrome import options
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService

driver = None


def pytest_addoption(parser):
    parser.addoption("--browser_name", action="store", default="chrome", help="browser selection")

@pytest.fixture(scope="function")
def browserInstance(request):
    global driver
    browser_name = request.config.getoption("--browser_name")

    options = Options()
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    if browser_name=="chrome":
        service_obj = ChromeService()
        driver = webdriver.Chrome(service=service_obj,options=options)

    elif browser_name=="firefox":
        service_obj = FirefoxService()
        driver = webdriver.Firefox(service=service_obj, options=options)

    driver.implicitly_wait(5)
    driver.get("https://rahulshettyacademy.com/loginpagePractise/")
    driver.maximize_window()
    yield driver
    driver.close()



# @pytest.hookimpl(hookwrapper=True)
# def pytest_runtest_makereport(item, report):
#     pytest_html = item.config.pluginmanager.getplugin('html')
#     outcome = yield
#     report = getattr(report, 'extra',[])
#
#     if report.when == 'call' or report.when == 'setup':
#         xfail = hasattr(report, 'wasxfail')
#         if(report.skipped and xfail) or (report.failed and not xfail):
#             reports_dir = os.path.join(os.path.dirname(__file__), 'reports')
#             file_name = os.path.join(reports_dir,report.nodeid.replace("::","_") + ".png")
#             print("file name is "+file_name)
#             _capture_screenshot(file_name)
#             if file_name:
#                 html = ('<div><img src="%s" alt="screenshot" style="width:304px;height:228px;"'
#                         'onclick="window.open(this.src)"align="right"/></div>' % file_name)
#                 extra.append(pytest_html.extra.html(html))
#         report.extra = extra
#
#
#
#
# def _capture_screenshot(file_name):
#     driver.get_screenshot_as_file(file_name)


import pytest
import os

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    pytest_html = item.config.pluginmanager.getplugin("html")

    outcome = yield
    report = outcome.get_result()

    extra = getattr(report, "extra", [])

    if report.when in ("call", "setup"):
        xfail = hasattr(report, "wasxfail")

        if (report.skipped and xfail) or (report.failed and not xfail):

            reports_dir = os.path.join(os.path.dirname(__file__), "reports")

            file_name = os.path.join(report.nodeid.replace("::", "_") + ".png")
            print("file name is " + file_name)
            _capture_screenshot(file_name)

            if file_name:

                html = (
                    '<div>'
                    '<img src="%s" alt="screenshot" '
                    'style="width:304px;height:228px;" '
                    'onclick="window.open(this.src)" align="right"/>'
                    '</div>'
                ) % file_name

                extra.append(pytest_html.extras.html(html))

        report.extra = extra

def _capture_screenshot(file_name):
    driver.get_screenshot_as_file(file_name)
