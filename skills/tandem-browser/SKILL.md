---
name: tandem-browser
description: >
  Skill for automating browser interactions using the tandem‑browser library (a thin wrapper around Playwright).
  Use when Kofi needs to: (1) Scrape data from websites that lack APIs, (2) Automate form submissions or UI tests,
  (3) Capture screenshots or PDFs of web pages for reporting, (4) Run lightweight end‑to‑end tests against web applications.
---

# Tandem‑Browser Skill

## Overview

Tandem‑browser provides a simple, high‑level API for controlling Chromium/Firefox/WebKit browsers. It is ideal for tasks that require interacting with web pages directly—such as scraping dynamic content, filling out forms, or verifying UI behavior—without the overhead of a full‑scale testing framework.

## Core Capabilities

### 1. Navigation & Interaction
- Open URLs, wait for selectors, click elements, type text, and select dropdown options.
- Handle navigation events (e.g., waiting for network idle).

### 2. Data Extraction
- Extract text, HTML, attributes, or JSON‑LD from page elements.
- Take screenshots or generate PDFs of pages or specific regions.

### 3. Automation & Testing
- Run repeatable sequences (login → navigate → submit) with built‑in waiting and retry logic.
- Assert on element presence, text content, or network responses.

### 4. Stealth & Anti‑Detection
- Configure user‑agent, viewport, and disable webdriver flags to reduce bot detection.
- Support proxies and custom headers for bypassing simple rate limits.

## Workflow: From Goal to Automated Browser Task

### Step 1: Define the Objective
Identify the web interaction needed (e.g., “scrape daily COVID‑19 case counts from a public dashboard”).

### Step 2: Write a Mini‑Script
Using the tandem‑browser API, create a short Python (or Node) script that:
- Launches the browser in headless mode.
- Navigates to the target URL.
- Waits for required elements to appear.
- Extracts the desired data or performs the desired actions.
- Optionally saves artifacts (screenshot, PDF, CSV).

### Step 3: Integrate with the Agent
Wrap the script as a callable function within this skill. The agent can invoke it via the skill’s entry point, pass parameters (URL, selectors, credentials), and receive the result (extracted data, screenshot path, etc.).

### Step 4: Handle Errors & Cleanup
The skill should:
- Catch navigation or selector timeouts.
- Retry flaky operations a limited number of times.
- Always close the browser context to avoid orphaned processes.

## Resources

### scripts/
- `run_tandem.py` – a reusable Python function `run_tandem(url, actions)` where `actions` is a list of dicts describing steps (e.g., `{type: "goto", url: ...}`, `{type: "click", selector: ...}`, `{type: "screenshot", path: ...}`).
- `example_scrape.py` – demonstrates scraping a table from a public site and returning CSV‑formatted data.
- `example_test.py` – shows a simple login‑form test with assertions.

### references/
- `tandem_browser_api.md` – condensed reference of the tandem‑browser methods (goto, click, fill, waitForSelector, screenshot, pdf, etc.).
- `selectors_cheatsheet.md` – tips for writing robust CSS/XPath selectors.
- `anti_detection.md` – recommendations for user‑agent, viewport, and avoiding detection.

### assets/
- None required (the skill relies solely on the tandem‑browser library and the browser binaries it downloads on first run).

---

**scripts/run_tandem.py**
```python
from tandem_browser import Browser
from typing import List, Dict, Any
import asyncio

async def run_tandem(actions: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Execute a list of browser actions and return a results dict.
    Supported action types:
      - goto: { "type": "goto", "url": str }
      - click: { "type": "click", "selector": str }
      - fill: { "type": "fill", "selector": str, "value": str }
      - wait: { "type": "wait", "selector": str, "timeout": int (ms) }
      - text: { "type": "text", "selector": str } -> returns innerText
      - screenshot: { "type": "screenshot", "path": str, "full_page": bool }
      - pdf: { "type": "pdf", "path": str }
    Returns:
      { "status": "success", "data": { ... } } or { "status": "error", "message": str }
    """
    browser = Browser()
    await browser.start()
    results = {}
    try:
        for i, act in enumerate(actions):
            act_type = act.get("type")
            if act_type == "goto":
                await browser.page.goto(act["url"], wait_until="networkidle")
            elif act_type == "click":
                await browser.page.click(act["selector"])
            elif act_type == "fill":
                await browser.page.fill(act["selector"], act["value"])
            elif act_type == "wait":
                await browser.page.wait_for_selector(act["selector"], timeout=act.get("timeout", 5000))
            elif act_type == "text":
                results[f"text_{i}"] = await browser.page.inner_text(act["selector"])
            elif act_type == "screenshot":
                await browser.page.screenshot(path=act["path"], full_page=act.get("full_page", False))
                results[f"screenshot_{i}"] = act["path"]
            elif act_type == "pdf":
                await browser.page.pdf(path=act["path"])
                results[f"pdf_{i}"] = act["path"]
            else:
                return {"status": "error", "message": f"Unknown action type: {act_type}"}
        return {"status": "success", "data": results}
    except Exception as e:
        return {"status": "error", "message": str(e)}
    finally:
        await browser.close()
```

**references/tandem_browser_api.md**
```
# Tandem‑Browser API (quick reference)

- `Browser()` – launch a new browser instance (headless by default).
- `await browser.start()` – start the browser and create a page.
- `await browser.page.goto(url, wait_until)` – navigate to a URL.
- `await browser.page.click(selector)` – click an element.
- `await browser.page.fill(selector, value)` – fill an input/textarea.
- `await browser.page.wait_for_selector(selector, timeout)` – wait for element to appear.
- `await browser.page.inner_text(selector)` – get visible text.
- `await browser.page.screenshot(path, full_page)` – save screenshot.
- `await browser.page.pdf(path)` – save PDF of the page.
- `await browser.close()` – shut down the browser.

All methods raise Playwright exceptions on failure; wrap in try/except.
```

**references/selectors_cheatsheet.md**
```
# Selector Tips
- Prefer data attributes: [data-id="product-price"]
- Avoid overly specific chains; keep them short.
- Use :visible or :not(:hidden) when needed.
- For dynamic IDs, use ^=, $=, or *= attribute matches.
- Combine: div.product > span.price[data-currency="USD"]
```

**references/anti_detection.md**
```
# Anti‑Detection Tips
- Launch with headless: false for debugging; headless: true for prod.
- Set a realistic user agent: await browser.page.setUserAgent("Mozilla/5.0 ...")
- Set viewport: await browser.page.setViewportSize({width: 1280, height: 720})
- Disable webdriver flag: await browser.page.addInitScript(() => { Object.defineProperty(navigator, 'webdriver', {get: () => undefined}); })
- Use proxies if needed: Browser(proxies=[{server: "http://proxy:3128"}])
```

---

**This skill enables Kofi to add reliable, scripted browser automation to any workflow—whether scraping public health dashboards, testing a provider’s portal, or generating audit‑ready screenshots—while keeping the implementation lightweight and easy to maintain.** 