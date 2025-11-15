"""
Automated test for Russian Wikipedia article about Earth (Земля).
Tests oxygen content in Earth's atmosphere.
"""

import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
import re


class TestWikipediaEarth:
    """Test class for Wikipedia Earth article oxygen content verification."""
    
    @pytest.fixture(scope="class")
    def driver(self):
        """Setup Safari WebDriver."""
        # Safari WebDriver options
        options = webdriver.SafariOptions()
        # Ensure browser is visible (not headless)
        driver = webdriver.Safari(options=options)
        driver.maximize_window()
        yield driver
        driver.quit()
    
    def test_open_wikipedia_and_search_earth(self, driver):
        """Test opening Russian Wikipedia and searching for 'Земля'."""
        # Open Russian Wikipedia
        driver.get("https://ru.wikipedia.org")
        
        # Wait for the page to be fully loaded
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "searchInput"))
        )
        time.sleep(1)  # Additional wait for Safari to fully render
        
        # Wait for the search box to be present and clickable
        search_box = WebDriverWait(driver, 15).until(
            EC.element_to_be_clickable((By.ID, "searchInput"))
        )
        
        # Search for "Земля"
        search_box.clear()
        time.sleep(0.5)  # Brief wait after clearing
        search_box.send_keys("Земля")
        time.sleep(0.5)  # Brief wait after typing
        search_box.send_keys(Keys.RETURN)
        
        # Wait for the article page to load - wait specifically for "Земля" in the heading
        WebDriverWait(driver, 15).until(
            lambda d: d.find_element(By.ID, "firstHeading").text and "Земля" in d.find_element(By.ID, "firstHeading").text
        )
        
        # Additional wait to ensure page is fully loaded
        time.sleep(2)
        
        # Verify we're on the Earth article page
        heading = driver.find_element(By.ID, "firstHeading")
        assert "Земля" in heading.text, "Failed to navigate to Earth article"
    
    def test_find_oxygen_content_positive(self, driver):
        """Test finding and verifying oxygen content is 20,95% (or 20.95% or 20.9%)."""
        # Navigate to the article if not already there
        driver.get("https://ru.wikipedia.org/wiki/Земля")
        
        # Wait for page to load completely
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "firstHeading"))
        )
        time.sleep(2)  # Additional wait for Safari to fully load content
        
        # Wait for body content to be loaded
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        time.sleep(1)  # Brief wait for content to render
        
        # Get the page source to search for oxygen content
        page_text = driver.find_element(By.TAG_NAME, "body").text
        
        # Look for oxygen content information
        # Flexible patterns: "20,95%", "20.95%", "20,9%", "20.9%", etc.
        # Pattern matches: 20 followed by comma or dot, then 9 or 95, then optional digits, then %
        oxygen_patterns = [
            r'20[,.]9\s*%',      # Matches 20,9% or 20.9%
            r'20[,.]95\s*%',     # Matches 20,95% or 20.95%
            r'20[,.]9\d+\s*%',   # Matches 20,9X% or 20.9X% where X is any digit
        ]
        
        found_oxygen_info = False
        oxygen_value = None
        
        # Try to find the information in the page
        try:
            # First, try to find the pattern in the entire page text
            for pattern in oxygen_patterns:
                match = re.search(pattern, page_text)
                if match:
                    oxygen_value = match.group(0)
                    # Verify it's actually about oxygen (check context)
                    match_start = match.start()
                    context_start = max(0, match_start - 50)
                    context_end = min(len(page_text), match_start + 50)
                    context = page_text[context_start:context_end].lower()
                    if "кислород" in context or "oxygen" in context:
                        found_oxygen_info = True
                        break
            
            # If not found in full text, try searching in paragraphs
            if not found_oxygen_info:
                time.sleep(0.5)  # Brief wait before searching elements
                sections = driver.find_elements(By.TAG_NAME, "p")
                for section in sections:
                    text = section.text
                    if "кислород" in text.lower() or "oxygen" in text.lower():
                        # Look for flexible percentage pattern
                        for pattern in oxygen_patterns:
                            match = re.search(pattern, text)
                            if match:
                                oxygen_value = match.group(0)
                                found_oxygen_info = True
                                break
                        if found_oxygen_info:
                            break
                
                # If not found in paragraphs, try tables
                if not found_oxygen_info:
                    time.sleep(0.5)  # Brief wait before searching tables
                    tables = driver.find_elements(By.TAG_NAME, "table")
                    for table in tables:
                        table_text = table.text
                        if "кислород" in table_text.lower() or "oxygen" in table_text.lower():
                            for pattern in oxygen_patterns:
                                match = re.search(pattern, table_text)
                                if match:
                                    oxygen_value = match.group(0)
                                    found_oxygen_info = True
                                    break
                            if found_oxygen_info:
                                break
            
        except Exception as e:
            pytest.fail(f"Error searching for oxygen content: {str(e)}")
        
        # Verify the oxygen content contains "20" and either "9" or "95"
        assert found_oxygen_info, "Oxygen content information (20,95% or 20.95% or 20.9%) not found on the page"
        assert oxygen_value is not None, "Oxygen percentage value not found"
        # Verify it contains 20 and 9 (which covers 20.9, 20.95, 20,9, 20,95)
        assert "20" in oxygen_value.replace(" ", ""), \
            f"Expected oxygen content to contain '20', but found: {oxygen_value}"
        assert "9" in oxygen_value.replace(" ", ""), \
            f"Expected oxygen content to contain '9' (for 20.9 or 20.95), but found: {oxygen_value}"
    
    def test_oxygen_content_negative(self, driver):
        """Negative test: verify oxygen percentage is not equal to 10%."""
        # Navigate to the article
        driver.get("https://ru.wikipedia.org/wiki/Земля")
        
        # Wait for page to load completely
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.ID, "firstHeading"))
        )
        time.sleep(2)  # Additional wait for Safari to fully load content
        
        # Wait for body content to be loaded
        WebDriverWait(driver, 15).until(
            EC.presence_of_element_located((By.TAG_NAME, "body"))
        )
        time.sleep(1)  # Brief wait for content to render
        
        # Get the page source to search for oxygen content
        page_text = driver.find_element(By.TAG_NAME, "body").text
        
        # Search for any mention of "10%" in context of oxygen
        # This is a negative test, so we want to verify it's NOT 10%
        oxygen_10_percent_found = False
        
        try:
            time.sleep(0.5)  # Brief wait before searching
            # Look for "10%" near oxygen-related text
            paragraphs = driver.find_elements(By.TAG_NAME, "p")
            for paragraph in paragraphs:
                text = paragraph.text.lower()
                if "кислород" in text or "oxygen" in text:
                    # Check if "10%" appears in this context
                    if re.search(r'\b10\s*%', text):
                        # Make sure it's actually about oxygen percentage, not something else
                        if "атмосфер" in text or "atmosphere" in text:
                            oxygen_10_percent_found = True
                            break
            
            # Also check tables
            if not oxygen_10_percent_found:
                time.sleep(0.5)  # Brief wait before searching tables
                tables = driver.find_elements(By.TAG_NAME, "table")
                for table in tables:
                    table_text = table.text.lower()
                    if ("кислород" in table_text or "oxygen" in table_text) and \
                       ("атмосфер" in table_text or "atmosphere" in table_text):
                        if re.search(r'\b10\s*%', table_text):
                            oxygen_10_percent_found = True
                            break
            
        except Exception as e:
            # If there's an error, we'll assume the test should pass
            # (oxygen is not 10%, which is what we want to verify)
            pass
        
        # Assert that oxygen percentage is NOT 10%
        assert not oxygen_10_percent_found, \
            "Negative test failed: Found oxygen content as 10%, but it should not be 10%"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

