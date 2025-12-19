from playwright.sync_api import sync_playwright

def verify_mobile_layout():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        # Emulate a mobile device
        context = browser.new_context(viewport={'width': 375, 'height': 667})
        page = context.new_page()

        # Navigate to the page
        page.goto("http://localhost:8080/index.html")

        # Wait for network idle to ensure everything is loaded
        page.wait_for_load_state('networkidle')

        # Take a screenshot
        page.screenshot(path="verification/mobile_layout.png")

        # Also check if mass is hidden (should be display: none)
        mass_element = page.locator("#H-mass")
        is_visible = mass_element.is_visible()
        print(f"Mass element visible: {is_visible}")

        browser.close()

if __name__ == "__main__":
    verify_mobile_layout()
