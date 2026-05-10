from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(
        headless=True,
        args=[
            "--use-fake-ui-for-media-stream",
            "--use-fake-device-for-media-stream"
        ]
    )
    page = browser.new_page()
    page.on("console", lambda msg: print(f"CONSOLE: {msg.type}: {msg.text}"))
    page.on("pageerror", lambda err: print(f"ERROR: {err}"))
    page.goto("http://localhost:7860")
    page.wait_for_timeout(1000)
    page.click("#start-button")
    
    # wait and check for errors
    for _ in range(10):
        page.wait_for_timeout(1000)
        
    print("Toast style:", page.locator("#error-toast").evaluate("el => el.style.display"))
    print("Toast text:", page.locator("#error-toast").inner_text())
    print("Start button text:", page.locator("#start-button").inner_text())
    
    browser.close()
