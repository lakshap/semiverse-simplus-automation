#!/usr/bin/env python
########################################################################################################################
#-----------------------------------------------------------------------------------------------------------------------
#                                  Copyright 2025-2027 The Lam Research Company
#                                       All Rights Reserved
#                                  Proprietary Information
#-----------------------------------------------------------------------------------------------------------------------
#
# REQUIREMENTS TESTED :
#       1. SW supports new measurement plan creation
#       2.
#
# SPECIAL CONSIDERATION :
# N/A
#
########################################################################################################################

import inspect
import time
import pytest
import asyncio

import pytest_asyncio
from pages.commom_utilities import CommonMethods
from pages.measurement import Measurement
from pages.logger_functions import setup_logger, extract_header, begin_step, end_step,log_step_result

@pytest.mark.asyncio
@pytest.mark.sanity
async def test_addtask(measurement_page):
    """Performs measurement analysis on the SIM application."""
    await measurement_page.click_measurement_tab()                
    await measurement_page.click_measurement_setup()              
    await measurement_page.click_add_button()                     
    await measurement_page.select_task_type("Space Profile")      
    await measurement_page.analyze_measurement() 

@pytest.mark.asyncio
@pytest.mark.sanity
async def test_analyze(measurement_page):
    """Performs measurement analysis on the SIM application."""
                        
    await measurement_page.add_space_profile('Test Task 1', 'Test Task 2', 'Space Profile')     
    await measurement_page.analyze_measurement()




