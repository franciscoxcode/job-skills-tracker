from playwright.sync_api import sync_playwright

def get_job_links(keyword, max_jobs=5):
    links = []

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        url = f"https://www.occ.com.mx/empleos/de-{keyword}/"
        print(f"Opening: {url}")

        page.goto(url)
        page.wait_for_timeout(5000)

        anchors = page.query_selector_all("a")
        print(f"Total anchors found: {len(anchors)}")

        for anchor in anchors:
            href = anchor.get_attribute("href")
            if href:
                print(href)

        browser.close()

    return links

if __name__ == "__main__":
    links = get_job_links("python")