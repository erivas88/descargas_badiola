from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    page = browser.new_page()

    page.goto("https://lms.santanderopenacademy.com/login")
    input("🔐 Loguéate y presiona ENTER...")

    page.goto("https://lms.santanderopenacademy.com/courses/374/pages/chapter-26-gonzalo-garrido")

    links = set()

    elements = page.query_selector_all("a[href*='chapter']")
    for el in elements:
        href = el.get_attribute("href")
        if href:
            links.add(href)

    with open("capitulos.txt", "w", encoding="utf-8") as f:
        for link in sorted(links):
            f.write(link + "\n")

    print(f"✅ {len(links)} links guardados")

    browser.close()