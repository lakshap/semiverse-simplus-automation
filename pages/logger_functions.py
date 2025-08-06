import logging
import os
from datetime import datetime
import inspect

def setup_logger():
    # Define the directory path where the log file should be created
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    log_directory = os.path.join(project_root, 'logs') # Create a 'logs' folder in the project
    
    # Ensure the directory exists, create it if it doesn't
    if not os.path.exists(log_directory):
        os.makedirs(log_directory)

    # Get the name of the calling script
    caller_frame = inspect.stack()[1]
    caller_script = caller_frame.filename
    script_name = os.path.basename(caller_script)
    log_file_name = os.path.splitext(script_name)[0] + '.log'

    # Combine the directory path with the log file name
    log_file_path = os.path.join(log_directory, log_file_name)

    # Create a logger
    script_logger = logging.getLogger(script_name)
    script_logger.setLevel(logging.DEBUG)

    # Create a file handler with 'w' mode to overwrite the log file each time
    handler = logging.FileHandler(log_file_path, mode='w')
    handler.setLevel(logging.DEBUG)

    # Create a logging format without date and time
    formatter = logging.Formatter('%(name)s - %(levelname)s - %(message)s')  # Corrected placeholder
    handler.setFormatter(formatter)

    # Add the handlers to the logger
    script_logger.addHandler(handler)

    return script_logger, log_file_path

def log_start_time(script_logger):
    # Log the start time at the beginning of the log file
    start_time = datetime.now()
    start_time_str = start_time.strftime('%Y-%m-%d %H:%M:%S')
    script_logger.info(f'Log started at: {start_time_str}')
    return start_time

def log_end_time(script_logger, start_time, total_steps, passed_steps, failed_steps):
    # Log the end time at the end of the log file
    end_time = datetime.now()
    end_time_str = end_time.strftime('%Y-%m-%d %H:%M:%S')

    # Calculate the duration
    duration = end_time - start_time
    duration_str = str(duration)

    script_logger.info(f'Log ended at: {end_time_str}')
    script_logger.info(f'Time taken: {duration_str}')
    script_logger.info(f'Total Steps: {total_steps}')
    script_logger.info(f'Passed Steps: {passed_steps}')
    script_logger.info(f'Failed Steps: {failed_steps}')

def extract_header(script_path):
    header_lines = []
    with open(script_path, 'r') as file:
        for line in file:
            if line.strip() == '':
                break
            header_lines.append(line.rstrip())
    return '\n'.join(header_lines)

def begin_step(logger, step_number, step_description, test_type):
    step_number[0] += 1
    logger.info(f"======================================STEP {step_number[0]} BEGINS =================================================")
    logger.info(f"Step Description : {step_description}")
    logger.info(f"Test Type : {test_type}")
    logger.info(f" ")

def end_step(logger, step_number):
    logger.info(f"======================================STEP {step_number[0]} ENDS =================================================")
    logger.info(f" ")

# def log_step_result(logger, step_number, result):
#     if result:
#         logger.info(f"***************************************STEP {step_number} PASSED ***************************************")
#     else:
#         logger.error(f"***************************************STEP {step_number} FAILED ***************************************")
#     logger.info(f" ")

def log_step_result(logger, step_number, result, passed_steps, failed_steps):
    if result:
        logger.info(f"***************************************STEP {step_number} PASSED ***************************************")
        passed_steps[0] += 1
    else:
        logger.error(f"***************************************STEP {step_number} FAILED ***************************************")
        failed_steps[0] += 1
    logger.info(f" ")
