# SIM Test Automation Framework

A Python-based test automation framework for testing the SIM (Semiconductor Inspection and Measurement) web application using Playwright and pytest.

## Project Structure

```
SIM/
├── pages/                          # Page Object Model classes
│   ├── __init__.py
│   ├── commom_utilities.py         # Base page class with common utilities
│   ├── measurement.py              # Measurement page interactions
│   └── logger_functions.py         # Logging utility functions
├── tests/                          # Test cases
│   ├── __init__.py
│   └── test_measurements.py        # Measurement functionality tests
├── reports/                        # Generated HTML test reports
├── conftest.py                     # pytest configuration and hooks
├── pytest.ini                     # pytest settings
├── requirements.txt                # Python dependencies
└── README.md                       # This file
```

## Features

- **Page Object Model (POM)**: Clean separation of test logic and page interactions
- **Async/Await Support**: Modern asynchronous test execution with playwright
- **Comprehensive Logging**: Detailed step-by-step logging with pass/fail tracking
- **HTML Reports**: Automatically generated test reports with screenshots
- **Flexible Test Markers**: Sanity and regression test categorization
- **Browser Automation**: Edge browser automation via Playwright

## Prerequisites

- Python 3.8 or higher
- Microsoft Edge browser installed

## Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd SIM
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate  # On Windows
   # source .venv/bin/activate  # On Linux/Mac
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Install Playwright browsers**
   ```bash
   playwright install msedge
   ```

## Configuration

### Application URL
The SIM application URL is configured in `pages/commom_utilities.py`:
```python
url = "http://10.56.40.71:3991/"
```

### Test Markers
Available test markers are defined in `pytest.ini`:
- `sanity`: Quick smoke tests
- `regression`: Comprehensive test suite

## Running Tests

### Run all tests
```bash
python -m pytest
```

### Run specific test file
```bash
python -m pytest tests/test_measurements.py
```

### Run tests by marker
```bash
python -m pytest -m sanity      # Run only sanity tests
python -m pytest -m regression  # Run only regression tests
```

### Run with verbose output
```bash
python -m pytest -v
```

## Test Reports

- **HTML Reports**: Generated in `reports/` directory
- **Logs**: Detailed execution logs with step-by-step information
- **Screenshots**: Automatic screenshot capture on failures (if configured)

## Test Scenarios

### Current Test Coverage

1. **test_analyze**: End-to-end measurement analysis workflow
   - Launch SIM web application
   - Navigate to Measurement tab
   - Access Measurement Setup
   - Add new measurement task
   - Select "Space Profile" task type
   - Execute measurement analysis

## Page Objects

### CommonMethods
Base class providing common browser operations:
- Browser launch and close
- Page navigation
- Element waiting

### Measurement
Measurement-specific page interactions:
- Tab navigation
- Task creation and configuration
- Measurement execution

## Logging

The framework includes comprehensive logging:
- **Step-by-step execution**: Each test step is logged with timestamps
- **Pass/fail tracking**: Automatic result logging
- **Error details**: Full exception information on failures
- **Browser state**: Page initialization and interaction logs

## Best Practices

1. **Page Object Model**: All page interactions are encapsulated in page classes
2. **Async/Await**: Proper handling of asynchronous operations
3. **Explicit Waits**: Playwright's auto-waiting for elements
4. **Fixtures**: pytest fixtures for setup and teardown
5. **Hooks**: Custom pytest hooks for result tracking

## Troubleshooting

### Common Issues

1. **Browser not launching**: Ensure Edge browser is installed and Playwright browsers are installed
2. **Element not found**: Check if application URL is accessible and elements exist
3. **Timeout errors**: Verify network connectivity and application responsiveness

### Debug Mode
Run tests with additional logging:
```bash
python -m pytest -s -v --log-cli-level=INFO
```

## Contributing

1. Follow the Page Object Model pattern
2. Add appropriate test markers (`@pytest.mark.sanity` or `@pytest.mark.regression`)
3. Include docstrings for test functions
4. Use async/await for all page interactions
5. Add logging for important steps

## Requirements Tested

1. SW supports new measurement plan creation
2. Analysis functionality for selected images

## License

Copyright 2025-2027 The Lam Research Company. All Rights Reserved. Proprietary Information.
