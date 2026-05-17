import os
import time
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.edge.service import Service as EdgeService

# URL của Moodle Demo
URL_HOME = "https://school.moodledemo.net/"
URL_COMM = "https://school.moodledemo.net/communication/configure.php?contextid=1587&instanceid=69&instancetype=coursecommunication&component=core_course"

# Khai báo đường dẫn tuyệt đối đến file Driver đang nằm cùng thư mục
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CHROME_PATH = os.path.join(BASE_DIR, "chromedriver.exe")
EDGE_PATH = os.path.join(BASE_DIR, "msedgedriver.exe")

class ConfigurationTesting(unittest.TestCase):

    # --- HÀM ẨN LOG RÁC CỦA TRÌNH DUYỆT ---
    def _get_chrome_options(self):
        options = webdriver.ChromeOptions()
        options.add_argument('--log-level=3') # Tắt mọi cảnh báo hệ thống của Chrome
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        return options

    def _get_edge_options(self):
        options = webdriver.EdgeOptions()
        options.add_argument('--log-level=3') # Tắt mọi cảnh báo hệ thống của Edge
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        return options

    def run_moodle_flow(self, driver, config_name):
        print(f"\n[{config_name}] Đang khởi chạy...")
        try:
            # 1. Truy cập trang chủ và Đăng nhập
            driver.get(URL_HOME)
            driver.find_element(By.LINK_TEXT, "Log in").click()
            time.sleep(2)
            
            driver.execute_script("arguments[0].value = 'teacher';", driver.find_element(By.ID, "username"))
            driver.execute_script("arguments[0].value = 'moodle26';", driver.find_element(By.ID, "password"))
            driver.find_element(By.ID, "loginbtn").click()
            time.sleep(4)

            # 2. Truy cập vào trang Feature 010
            driver.get(URL_COMM)
            time.sleep(3)

            # 3. Kiểm tra tính tương thích
            provider_dropdown = driver.find_element(By.ID, "id_selectedcommunication")
            self.assertTrue(provider_dropdown.is_displayed(), f"Lỗi hiển thị form trên {config_name}")
            
            print(f"[{config_name}] -> PASSED")
            
        except Exception as e:
            print(f"[{config_name}] -> FAILED: {str(e)}")
            self.fail(f"Test thất bại trên {config_name}")
        finally:
            driver.quit()

    # ==========================================
    # 1. GOOGLE CHROME
    # ==========================================
    def test_cfg001_chrome_desktop(self):
        service = ChromeService(executable_path=CHROME_PATH)
        driver = webdriver.Chrome(service=service, options=self._get_chrome_options())
        driver.maximize_window()
        self.run_moodle_flow(driver, "CFG-001: Chrome Desktop (1920x1080)")

    def test_cfg002_chrome_mobile(self):
        service = ChromeService(executable_path=CHROME_PATH)
        driver = webdriver.Chrome(service=service, options=self._get_chrome_options())
        driver.set_window_size(390, 844) 
        self.run_moodle_flow(driver, "CFG-002: Chrome Mobile View (390x844)")

    # ==========================================
    # 2. MICROSOFT EDGE
    # ==========================================
    def test_cfg003_edge_desktop(self):
        service = EdgeService(executable_path=EDGE_PATH)
        driver = webdriver.Edge(service=service, options=self._get_edge_options())
        driver.maximize_window()
        self.run_moodle_flow(driver, "CFG-003: Edge Desktop (1920x1080)")

    def test_cfg004_edge_mobile(self):
        service = EdgeService(executable_path=EDGE_PATH)
        driver = webdriver.Edge(service=service, options=self._get_edge_options())
        driver.set_window_size(390, 844) 
        self.run_moodle_flow(driver, "CFG-004: Edge Mobile View (390x844)")

if __name__ == "__main__":
    unittest.main(verbosity=2)