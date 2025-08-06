import pytest
import asyncio
from playwright.async_api import async_playwright

url = "http://10.56.40.71:3991/"

class CommonMethods:

    IMAGE_INFO = "//button[text()='Image Info']"

    def __init__(self, logger):
        self.page = None
        self.browser = None
        self.context = None
        self.logger = logger

    async def launch_browser(self, selector=None):
        try:
            self.context = await async_playwright().start()
            self.browser = await self.context.chromium.launch(channel='msedge', headless=False)  # Launch a browser instance for Edge
            self.page = await self.browser.new_page()  # Open a new browser page
            await self.page.goto(url, timeout=60000, wait_until='networkidle')  # Navigate to the specified URL with increased timeout
            if selector is not None:
                await self.page.wait_for_selector(selector, timeout=10000)
            self.logger.info(f"Browser launched and navigated to {url}. Page initialized: {self.page is not None}")
        except Exception as e:
            self.logger.error(f"Error during browser launch: {e}")
            raise e

    async def close_browser(self):
        try:
            if self.browser:
                await self.browser.close()
            if self.context:
                await self.context.stop()
            self.logger.info("Browser closed.")
        except Exception as e:
            self.logger.error(f"Error during browser close: {e}")
            raise e