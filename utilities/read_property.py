import configparser
config = configparser.RawConfigParser()
config.read(".\\Configuration\\config.ini")

class ReadConfig:
    @staticmethod
    def get_login_url ():
        login_url=config.get('Login_info','base_url')
        return login_url
    @staticmethod
    def get_login_username():
        login_username=config.get('Login_info','user_name')
        return login_username
    @staticmethod
    def get_login_password():
        login_password=config.get('Login_info','pass_word')
        return login_password

    @staticmethod
    def get_login_url_hrm ():
        login_url_hrm=config.get('Login_info_hrm','base_url_hrm')
        return login_url_hrm
    @staticmethod
    def get_login_username_hrm():
        login_username_hrm=config.get('Login_info_hrm','user_name_hrm')
        return login_username_hrm
    @staticmethod
    def get_login_password_hrm():
        login_password_hrm=config.get('Login_info_hrm','pass_word_hrm')
        return login_password_hrm