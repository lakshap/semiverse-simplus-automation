from pages.commom_utilities import CommonMethods
import pytest
import asyncio
from playwright.async_api import async_playwright

class Measurement(CommonMethods):

    def __init__(self, page, logger):
        super().__init__(logger)
        self.page = page
        self.add_button = page.locator('//*[@id="lam-nav-6-panel"]/app-measurement-setup/div/div[1]/button')
        self.task_type = page.locator("//div[@col-id='task_type' and @role='gridcell']")
        self.dropdown_options = page.locator('div[role="option"]')

        # Individual locator variables (matching JavaScript MainPage.js pattern)
        self.image_info_button = page.locator('//button[text()="Image Info"]')
        self.measurement_tab = page.locator('#lam-nav-2')
        self.measurement_setup_tab = page.locator('#lam-nav-6')
        self.add_measurement_button = page.locator('//Button[text()="Add"]')
        self.analyze_button = page.locator('//Button[text()="Analyze"]')
        self.combo_box_textbox = page.locator('lam-combo-box.flex-grow-1')
        self.meas_plan_clear = page.locator('//lam-combo-box[@class="flex-grow-1"]//button[@lamtooltip="Clear all"]')
        self.analyze_button_by_name = page.locator('button[name="Analyze"]')
        self.analyzing_text = page.locator('text=Analyzing...')
        self.success_message = page.locator('text=Success Measurement result')
        self.meas_plan_val = page.locator('//lam-combo-box[@class="flex-grow-1"]//li[text()="QA_ref"]')
        self.add_ref_lineBtn=page.locator('//sim-ref-line-setup//button[text()="Add"]')
        self.ref_line_setup=page.locator('//button[text()="Reference Line Setup"]')
        
        # AG-Grid Locators as individual variables
        self.table_grid = page.locator('//app-data-table//div[@data-ref="eGridRoot"]')
        self.all_column_headers = page.locator('//app-data-table//div[@data-ref="eGridRoot"]//div[@class="ag-header-container"]//div[@role="columnheader"]')
        self.all_grid_rows = page.locator('//app-data-table//div[@data-ref="eGridRoot"]//div[@role="rowgroup"]//div[@role="row"]')
        self.table_scroll_spacer = page.locator('div.ag-body-vertical-scroll-viewport')
        self.upper_canvas = page.locator('//canvas[@class="upper-canvas"]')
        
        # Space Profile Locators
        self.add_button = page.locator('button:has-text(" Add")')
        self.input_editor = page.locator('//div[@col-id="task_name"]//input[@aria-label="Input Editor"]')
        self.task_type_field = page.locator('//div[@col-id="task_type"]//div[@data-ref="eDisplayField"]')
        self.task_type_field = page.locator('//div[@col-id="task_type"]//div[@data-ref="eDisplayField"]')
        self.select_field_label = page.locator('label:has-text("Select Field")')
        
        # Additional locators for enhanced functionality
        self.loading_indicator = page.locator('.loading-spinner, .analyzing')
        self.error_message = page.locator('.error-message, .alert-danger')
        self.progress_bar = page.locator('.progress-bar')
        self.export_excel_button = page.locator('//button[contains(text(), "Export") or contains(text(), "Excel")]')
        
        # View change locators
        self.view_dropdown_button = page.locator('//i[@class="bi bi-chevron-down ms-2"]')
        #self.horizontal_split_option = page.locator('//a[text()=" Horizontal Split "]')
        
        # Dynamic locators
        self.task_type_option = lambda profile_type: page.locator(f'//div[contains(@class, "ag-popup")]//div[@aria-label="Select Field"]//span[text()="{profile_type}"]')
        self.task_by_name = lambda task_name: page.locator(f'//div[@col-id="task_name" and text()="{task_name}"]')

    async def click_measurement_tab(self):
        await self.measurement_tab.click()
        self.logger.info("Measurement tab clicked.")

    async def click_measurement_setup(self):
        await self.measurement_setup_tab.click()
        self.logger.info("Measurement setup tab clicked.")

    async def click_add_button(self):
        await self.add_button.click()
        self.logger.info("ADD button clicked.")

    async def select_task_type(self, task_type):
        await self.task_type.click()

        await self.dropdown_options.first.wait_for(timeout=10000)

        options = await self.dropdown_options.all()
        for option in options:
            text = await option.inner_text()
            self.logger.info(f"Option text: {text}")

        for option in options:
            text = await option.inner_text()
            if task_type in text:
                await option.click()
                self.logger.info(f"Clicked option text: {text}")
                self.logger.info(f"{task_type} option clicked.")
                break

    async def analyze_measurement(self):
        await self.analyze_button.click(timeout=10000)
        self.logger.info("Analyze button clicked.")
    
    async def add_space_profile(self, task_name1='spaceP', task_name2='space2', profile_type='Space Profile'):
        """Add space profile with two tasks and analyze."""
        self.logger.info(f"Starting add_space_profile with tasks: {task_name1}, {task_name2}, profile: {profile_type}")
        
        # Wait for measurement tab and navigate to setup
        await self.measurement_tab.wait_for(state='visible')
        await self.measurement_tab.click()
        
        await self.measurement_setup_tab.click()        
        self.logger.info("Successfully navigated to measurement setup")
        
        # Add first task
        self.logger.info("Adding first task - clicking add button")
        await self.add_button.click()
        await self.page.keyboard.type(task_name1)
        await self.task_type_field.click()
        await self.task_type_option(profile_type).click()
        self.logger.info(f"First task '{task_name1}' added successfully")
        
        # Add second task
        self.logger.info("Adding second task - clicking add button")
        await self.add_button.click()
        await self.page.keyboard.type(task_name2)
        await self.task_type_field.click()
        await self.task_type_option(profile_type).click()        
        await self.page.keyboard.press('Enter')        
        self.logger.info("add_space_profile completed successfully!")
        
    async def select_task(self,task_name):
        await self.task_by_name(task_name).click()

    async def change_view(self, view_name):
        await self.view_dropdown_button.click()
        await self.page.locator(f'//a[text()=" {view_name} "]').click()
        print(f"Changed view to: {view_name}")