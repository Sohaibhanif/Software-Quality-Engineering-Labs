import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

URL = "https://demoqa.com/dynamic-properties"
TARGET_ID = "visibleAfter"  # Appears in the DOM & becomes visible after ~5 seconds


def measure_implicit_wait(timeout: int = 10) -> float:
    driver = webdriver.Chrome()
    try:
        driver.implicitly_wait(timeout)
        driver.get(URL)

        start = time.perf_counter()
        elem = driver.find_element(By.ID, TARGET_ID)
        elapsed = time.perf_counter() - start

        print(f"[Implicit Wait] Located '{elem.text}' in {elapsed:.2f} seconds")
        return elapsed
    finally:
        driver.quit()


def measure_explicit_wait(timeout: int = 15) -> float:
    driver = webdriver.Chrome()
    try:
        driver.get(URL)
        wait = WebDriverWait(driver, timeout)

        start = time.perf_counter()
        elem = wait.until(EC.visibility_of_element_located((By.ID, TARGET_ID)))
        elapsed = time.perf_counter() - start

        print(f"[Explicit Wait] Located & verified visible '{elem.text}' in {elapsed:.2f} seconds")
        return elapsed
    finally:
        driver.quit()


if __name__ == "__main__":
    implicit_time = measure_implicit_wait(timeout=10)
    explicit_time = measure_explicit_wait(timeout=15)

    print("\n--- Timing Comparison ---")
    print(f"Implicit Wait time: {implicit_time:.2f}s")
    print(f"Explicit Wait time: {explicit_time:.2f}s")
    print(f"Difference (Explicit - Implicit): {explicit_time - implicit_time:+.2f}s")