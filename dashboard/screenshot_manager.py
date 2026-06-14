import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service

from webdriver_manager.chrome import ChromeDriverManager


def capture_dashboard():

    os.makedirs(
        "outputs/screenshots",
        exist_ok=True
    )

    options = webdriver.ChromeOptions()

    options.add_argument("--headless")
    options.add_argument("--window-size=1920,1080")

    driver = webdriver.Chrome(
        service=Service(
            ChromeDriverManager().install()
        ),
        options=options
    )

    driver.get(
        "http://localhost:8501"
    )

    time.sleep(5)

    driver.save_screenshot(
        "outputs/screenshots/dashboard_home.png"
    )

    driver.quit()

    print(
        "Dashboard Screenshot Saved"
    )


if __name__ == "__main__":
    capture_dashboard()