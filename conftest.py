import pytest
import os
from pathlib import Path
from pages.logger_functions import setup_logger, log_end_time, log_start_time, extract_header, begin_step, end_step,log_step_result
import inspect
from pages.commom_utilities import CommonMethods
from pages.measurement import Measurement
import pytest_asyncio

def pytest_configure(config):
    if config.invocation_params.args:
        script_name = os.path.basename(config.invocation_params.args[0])
        report_name = f"reports/{os.path.splitext(script_name)[0]}.html"
        os.makedirs(os.path.dirname(report_name), exist_ok=True)
        config.option.htmlpath = report_name
        config.option.self_contained_html = True
        print(f"Script name: {script_name}")
        print(f"Report name: {report_name}")
    else:
        print("No script name found in invocation parameters.")

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Pytest hook to access test reports.
    This hook sets a report attribute for each phase of a test call (setup, call, teardown),
    which can then be accessed in fixtures during teardown.
    """
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()

    # Set a report attribute for each phase of a call
    setattr(item, "rep_" + rep.when, rep)

@pytest.fixture(scope="session")
def test_results_dir() -> Path:
    """Create test results directory if it doesn't exist."""
    results_dir = Path("test-results")
    results_dir.mkdir(exist_ok=True)
    return results_dir

@pytest_asyncio.fixture(scope="function")
async def measurement_page(request):
    """Pytest fixture to set up and tear down the browser and logging for each test function."""
    # Set up logger and logging variables
    script_logger, log_file_path = setup_logger()
    current_script_path = inspect.getfile(inspect.currentframe())
    header_info = extract_header(current_script_path)
    script_logger.info(header_info)
    step_number = [0]
    passed_steps = [0]
    failed_steps = [0]
    
    # Begin step logging
    description = request.node.obj.__doc__  # Get docstring from test
    begin_step(script_logger, step_number, description, 'Normal')
    
    # Set up browser and page objects
    comm_methods = CommonMethods(script_logger)
    await comm_methods.launch_browser()
    measurement = Measurement(comm_methods.page, script_logger)
    
    yield measurement  # Run the test
    
    # Check if the test passed or failed using the pytest hook
    if hasattr(request.node, 'rep_call'):
        test_passed = request.node.rep_call.passed
        log_step_result(script_logger, step_number[0], test_passed, passed_steps, failed_steps)
    
    await comm_methods.close_browser()
    end_step(script_logger, step_number)

