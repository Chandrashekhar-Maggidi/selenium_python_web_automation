import time

import pytest

from pageobjects.login_page import Login
from testcases.conftest import set_up
from utilities.read_property import  ReadConfig
from utilities.custom_logger import  LogGen

class TestLogin_3 :
    base_url = ReadConfig.get_login_url()
    user_name = ReadConfig.get_login_username()
    pass_word = ReadConfig.get_login_password()

    logger = LogGen.loggen()


    @pytest.mark.fullregression
    def test_login_page_title_3(self,set_up):
        self.logger.info("test_login_page_title testcase started")
        self.driver=set_up
        self.driver.get(self.base_url)
        act_title=self.driver.title
        exp_title = "nopCommerce demo store. Login"
        if act_title == exp_title:
            assert True
            self.driver.close()
            self.logger.info("Login page title got passed")
        else :
            self.driver.save_screenshot(".\\Screenshots\\" + "test_login_page_title.png",
                                        format='%(asctime)s: %(levelname)s: %(message)s',
                                        datefmt='%m/%d/%Y %I:%M:%S %p')
            self.driver.close()
            self.logger.info("Login page title got failed")
            assert False
        self.logger.info("test_login_page_title testcase completed")






