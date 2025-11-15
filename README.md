# Wikipedia Earth Article Test Project

This project contains automated tests for the Russian Wikipedia article about Earth (Земля), specifically testing the oxygen content information in Earth's atmosphere.

## Prerequisites

1. **Python 3.7 or higher** - Make sure Python is installed on your system
2. **Safari WebDriver (safaridriver)** - Safari WebDriver should be enabled on macOS

### Enabling Safari WebDriver

On macOS, you need to enable Safari WebDriver:

1. Open Safari
2. Go to **Safari > Preferences > Advanced**
3. Check the box **"Show Develop menu in menu bar"**
4. Go to **Develop > Allow Remote Automation**
5. In Terminal, run:
   ```bash
   sudo safaridriver --enable
   ```
   You may need to enter your password.

## Installation

1. **Clone or navigate to the project directory:**
   ```bash
   cd /path/to/project
   ```

2. **Create a virtual environment (recommended):**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # or
   venv\Scripts\activate  # On Windows
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Running the Tests

### Run all tests:
```bash
pytest test_wikipedia_earth.py -v
```

### Run with more detailed output:
```bash
pytest test_wikipedia_earth.py -v -s
```

### Run a specific test:
```bash
pytest test_wikipedia_earth.py::TestWikipediaEarth::test_find_oxygen_content_positive -v
```

### Run with HTML report (optional):
```bash
pip install pytest-html
pytest test_wikipedia_earth.py -v --html=report.html
```

## Test Description

The test suite includes the following tests:

1. **test_open_wikipedia_and_search_earth**: Opens Russian Wikipedia and searches for "Земля" (Earth)
2. **test_find_oxygen_content_positive**: Finds and verifies that the oxygen content in Earth's atmosphere contains "20,95%"
3. **test_oxygen_content_negative**: Negative test that verifies the oxygen percentage is NOT equal to "10%"

## Notes

- The tests use Safari WebDriver, so Safari browser will open visibly (not in headless mode)
- The browser window will be maximized during test execution
- Tests are designed to work with the Russian Wikipedia website structure
- The tests include proper waits and error handling for robust execution

## Troubleshooting

### Safari WebDriver Issues

If you encounter issues with Safari WebDriver:

1. Make sure Safari is updated to the latest version
2. Verify that "Allow Remote Automation" is enabled in Safari preferences
3. Check that `safaridriver --enable` was run successfully
4. Try running `safaridriver --version` to verify it's working

### Test Failures

If tests fail:

1. Check your internet connection
2. Verify that the Russian Wikipedia website is accessible
3. The page structure might have changed - check if the article still exists and has the expected content
4. Run tests with `-s` flag to see more detailed output: `pytest test_wikipedia_earth.py -v -s`

## Project Structure

```
.
├── test_wikipedia_earth.py  # Main test file
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

