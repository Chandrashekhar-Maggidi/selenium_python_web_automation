import pytest
from selenium import webdriver
from pytest_metadata.plugin import metadata_key
@pytest.fixture
def set_up (browser):
    if browser == "chrome":
        driver = webdriver.Chrome()
        print("Launching chrome")
        return driver
    elif browser == "firefox":
        driver = webdriver.Firefox()
        print("Launching firefox")
        return driver
    elif browser == "edge":
        driver = webdriver.Edge()
        print("Launching edge")
        return driver
    elif browser == "safari":
        driver = webdriver.Safari()
        print("Launching safari")
        return driver
    else :
        return None



def pytest_addoption(parser):  # This will get the value from CLI/hooks
    parser.addoption("--browser")

@pytest.fixture
def browser(request): # This will return the browser value setup method
    return request.config.getoption("--browser")

#===============PyTest HTML reports================
from pytest_metadata.plugin import metadata_key

# Add environment information to HTML Report
def pytest_configure(config):
    config.stash[metadata_key]["Project Name"] = "nop Commerce"
    config.stash[metadata_key]["Module Name"] = "Jobs"
    config.stash[metadata_key]["Tester"] = "Chandra"


# Remove or modify environment information in HTML Report
@pytest.hookimpl(optionalhook=True)
def pytest_metadata(metadata):
    metadata.pop("JAVA_HOME", None)
    metadata.pop("Plugins", None)
