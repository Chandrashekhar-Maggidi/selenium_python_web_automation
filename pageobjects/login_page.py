
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class Login :
    text_box_username = "username"
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def set_username (self, username):
        self.driver.find_element(By.ID,'Email').clear()
        self.driver.find_element(By.ID,'Email').send_keys(username)
    def set_password (self, password):
        self.driver.find_element(By.ID, 'Password').clear()
        self.driver.find_element(By.ID, 'Password').send_keys(password)
    def login(self):
        self.driver.find_element(By.XPATH, '//button[@class="button-1 login-button"]').click()
    def logout(self):
        self.driver.find_element(By.XPATH, "//a[text()='Logout']").click()

    def set_username_hrm(self, username):
        username_txt = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, '//input[@name="username"]')
            )
        )
        username_txt.clear()
        username_txt.send_keys(username)

    def set_password_hrm(self, password):
        password_txt = self.wait.until(
            EC.visibility_of_element_located(
                (By.XPATH, '//input[@name="password"]')
            )
        )
        password_txt.clear()
        password_txt.send_keys(password)

    def login_hrm(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, '//button[@type="submit"]')
            )
        ).click()

    def profile_drop_down_hrm(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.CLASS_NAME, "oxd-userdropdown-tab")
            )
        ).click()

    def logout_btn_hrm(self):
        self.wait.until(
            EC.element_to_be_clickable(
                (By.XPATH, "//a[text()='Logout']")
            )
        ).click()
