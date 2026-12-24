"""Runs against a brand-new disposable EduTrack database, never your class data."""

import os
import sys
import tempfile
import threading
from pathlib import Path

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from waitress import create_server

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app import create_app


def check_ui(driver, base):
    def find(selector):
        return driver.find_element(By.CSS_SELECTOR, selector)

    def go(selector):
        old_page = find("html")
        find(selector).click()
        WebDriverWait(driver, 10).until(EC.staleness_of(old_page))
        WebDriverWait(driver, 10).until(
            lambda d: d.execute_script("return document.readyState") == "complete"
        )

    def sign_in(username, password):
        driver.get(base)
        find("[name=username]").send_keys(username)
        find("[name=password]").send_keys(password)
        go("button")

    sign_in("teacher", "Teach123!")
    assert find("h1").text == "Class overview"
    go("#course-1")
    score = find("#row-1 [name=score]")
    score.clear()
    score.send_keys("87")
    go("#row-1 button")
    assert "Grade saved" in find(".notice").text
    print("PASS 1   Teacher signs in and changes Maya's mark to 87.")
    go("a[href='/reports']")
    assert "81.4" in find("body").text
    print("PASS 2   DB101 class average changes from 80.8 to 81.4.")
    go("nav a[href='/studio']")
    go(".studio button")
    assert len(driver.find_elements(By.CSS_SELECTOR, "article")) == 3
    find("article summary").click()
    assert "Primary key" in find("article details").text
    Select(find("[name=kind]")).select_by_value("summary")
    go(".studio button")
    assert "3 of 5" in find(".result").text
    print("PASS 3   Three quiz questions, answer reveal and feedback summary.")
    go(".exit")
    sign_in("maya", "Learn123!")
    assert not driver.find_elements(By.CSS_SELECTOR, "a[href='/reports']")
    go("#course-1")
    assert "87%" in find("main").text
    assert not driver.find_elements(By.NAME, "score")
    print("PASS 4   Maya reads 87% and has no grade editor.")
    go(".back")
    go("#course-3")
    go(".lesson button")
    assert "Lesson completed" in find(".green").text
    driver.get(base + "/reports")
    assert "Forbidden" in find("h1").text
    print("PASS 5   Maya completes Python. Teacher reports stay blocked.")


if __name__ == "__main__":
    opts = webdriver.ChromeOptions()
    opts.add_argument("--headless=new")
    opts.add_argument("--window-size=1440,950")
    if os.getenv("CHROME_BINARY"):
        opts.binary_location = os.environ["CHROME_BINARY"]
    with tempfile.TemporaryDirectory() as temp:
        app = create_app(Path(temp) / "ui.sqlite")
        app.logger.disabled = True
        server = create_server(app, host="127.0.0.1", port=0)
        threading.Thread(target=server.run, daemon=True).start()
        try:
            with webdriver.Chrome(
                options=opts, service=Service(os.getenv("CHROMEDRIVER"))
            ) as browser:
                print("Chrome", browser.capabilities["browserVersion"])
                check_ui(browser, "http://127.0.0.1:" + str(server.effective_port))
        finally:
            server.close()
