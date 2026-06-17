import time

import pytest

from pageobjects.login_page import Login
from utilities.read_property import ReadConfig
from utilities.custom_logger import LogGen
from utilities import xlutility


class TestLogin_5:

    base_url = ReadConfig.get_login_url_hrm()
    path = "D:\\Python-Selenium\\nopcommercelogindata.xlsx"

    logger = LogGen.loggen()


    @pytest.mark.fullregression
    def test_login_app_5(self, set_up):

        self.logger.info("test_login_app testcase started")

        self.driver = set_up
        self.driver.get(self.base_url)

        self.lp = Login(self.driver)

        self.rows = xlutility.get_row_count(self.path, "Sheet1")
        print(self.rows, "- No of rows")

        self.columns = xlutility.get_column_count(self.path, "Sheet1")
        print(self.columns, "- No of columns")

        list_status = []

        for r in range(1, self.rows + 1):

            self.user_name = xlutility.read_data(
                self.path, "Sheet1", r, 1
            )
            self.pass_word = xlutility.read_data(
                self.path, "Sheet1", r, 2
            )
            self.exp = xlutility.read_data(
                self.path, "Sheet1", r, 3
            )

            self.lp.set_username_hrm(self.user_name)
            self.lp.set_password_hrm(self.pass_word)
            self.lp.login_hrm()

            time.sleep(2)

            act_dashboard_url = self.driver.current_url
            exp_dashboard_url = (
                "https://opensource-demo.orangehrmlive.com/"
                "web/index.php/dashboard/index"
            )

            if act_dashboard_url == exp_dashboard_url:

                if self.exp.lower() == "pass":
                    self.logger.info("****** PASS ******")
                    list_status.append("pass")

                    self.lp.profile_drop_down_hrm()
                    self.lp.logout_btn_hrm()

                elif self.exp.lower() == "fail":
                    self.logger.info("****** FAILED ******")
                    list_status.append("fail")

                    self.lp.profile_drop_down_hrm()
                    self.lp.logout_btn_hrm()

            else:

                if self.exp.lower() == "pass":
                    self.logger.info("****** FAILED ******")
                    list_status.append("fail")

                elif self.exp.lower() == "fail":
                    self.logger.info("****** PASSED ******")
                    list_status.append("pass")

            time.sleep(2)

        if "fail" not in list_status:
            self.logger.info(
                "****** Login DDT Test Case is Passed ******"
            )
            self.driver.quit()
            assert True

        else:
            self.logger.info(
                "****** Login DDT Test Case is Failed ******"
            )
            self.driver.quit()
            assert False

        self.logger.info("test_login_app testcase completed")