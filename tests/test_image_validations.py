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
from playwright.async_api import expect
import pytest_asyncio
from pages.commom_utilities import CommonMethods
from pages.measurement import Measurement
import os
import sys
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
from image_vision.find_ref_line import find_ref_line_coordinates, drag_ref_line_down
from image_vision.distance_calculator import analyze_ref_line_to_range_distances

@pytest.mark.asyncio
@pytest.mark.sanity
async def test_compare_min_max_distance(measurement_page, test_results_dir):
        await measurement_page.change_view("Horizontal Split")
        await measurement_page.page.wait_for_timeout(5000)

        screenshot_path = os.path.join(test_results_dir, 'measurement_setup.png')
        await measurement_page.upper_canvas.screenshot(path=screenshot_path)
        
        await measurement_page.add_space_profile('Test Task 1', 'Test Task 2', 'Space Profile')
        await measurement_page.select_task('Test Task 1')

        await measurement_page.page.wait_for_timeout(5000)
        
        # Verification step - check if the first task was created
        try:
            await expect(measurement_page.task_by_name('Test Task 1')).to_be_visible(timeout=5000)
            print(" First task 'Test Task 1' is visible on the page")
        except Exception as e:
            print(f" First task 'Test Task 1' is NOT visible: {e}")
        
        screenshot_path = os.path.join(test_results_dir, 'measurement_setup2.png')
        await measurement_page.upper_canvas.screenshot(path=screenshot_path)
        print(f"Second screenshot taken: {screenshot_path}")
        
        # Analyze distances BEFORE drag
        before_analysis =  analyze_ref_line_to_range_distances(screenshot_path)
        
        # Fail the test if distance analysis fails
        if not before_analysis:
            pytest.fail("Distance analysis failed - could not find ref line or min/max range objects")
        
        # Find and drag ref line
        ref_line_coords =  find_ref_line_coordinates(screenshot_path)
        
        if not ref_line_coords:
            pytest.fail("No ref line found - test cannot proceed without ref line coordinates")
            
        print(f"Found ref line at: {ref_line_coords[0]}")
        
        # Verify we have min/max ranges from the analysis
        if not before_analysis.get('distances') or len(before_analysis['distances']) < 2:
            pytest.fail(f"Insufficient min/max range objects found. Expected at least 2, found {len(before_analysis.get('distances', []))}")
        
        print(f"Found {len(before_analysis['distances'])} min/max range objects for distance analysis")
        
        # Drag the ref line down 200 pixels
        await drag_ref_line_down(measurement_page.page, measurement_page.upper_canvas, ref_line_coords, pixels_down=200)
        print("Ref line dragged down 200 pixels")
        
        await measurement_page.page.wait_for_timeout(3000)
        
        # Take screenshot and analyze AFTER drag
        screenshot_after = os.path.join(test_results_dir, 'measurement_setup_after_drag.png')
        await measurement_page.upper_canvas.screenshot(path=screenshot_after)
        
        print("=== DISTANCE ANALYSIS AFTER DRAG ===")
        after_analysis =  analyze_ref_line_to_range_distances(screenshot_after)
        
        # Fail the test if after-drag analysis fails
        if not after_analysis:
            pytest.fail("After-drag distance analysis failed - could not find ref line or min/max range objects")
        
        # Compare distances
        if not (before_analysis and after_analysis):
            pytest.fail("Distance analysis failed - missing before or after analysis data")
            
        print("=== DISTANCE COMPARISON ===")
        before_distances = before_analysis['distances']
        after_distances = after_analysis['distances']
        
        # Ensure we have the same number of distance measurements
        if len(before_distances) != len(after_distances):
            pytest.fail(f"Mismatch in distance measurements: before={len(before_distances)}, after={len(after_distances)}")
            
        tolerance = 5.0
        
        for i in range(min(len(before_distances), len(after_distances))):
            before_dist = before_distances[i]['distance']
            after_dist = after_distances[i]['distance']
            diff = abs(before_dist - after_dist)
            status = "MAINTAINED" if diff <= tolerance else "CHANGED"
            
            print(f"Range {i+1}: Before={before_dist:.2f}px, After={after_dist:.2f}px, Diff={diff:.2f}px, Status={status}")
            expect(diff, f"Distance for Range {i+1} changed by {diff:.2f}px, which is more than the tolerance of {tolerance}px").to_be_less_than_or_equal_to(tolerance)
        
        # Add timeout at the end of function
        await measurement_page.page.wait_for_timeout(5000)    






