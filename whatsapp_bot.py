from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import time

# --- CONFIGURATION ---
# Replace these with your target numbers for testing locally. 
# Do not commit real numbers to GitHub!
phone_numbers = [
    "+1234567890", 
    "+0987654321"
]

message = (
    "Check Out Our New Website\n"
    "http://www.yourwebsite.com/ \n\n"
    "Service A: Price\n"
    "Service B: Price"
)
# ---------------------

def send_whatsapp_message(driver, phone_number, message, first_iteration):
    """
    Sends a WhatsApp message to the given phone number using the provided driver.
    """
    try:
        chat_url = f"https://api.whatsapp.com/send/?phone={phone_number}&text&type=phone_number&app_absent=1"
        driver.get(chat_url)

        # Wait for the "Use WhatsApp Web" button
        WebDriverWait(driver, 20).until(
            EC.element_to_be_clickable((By.LINK_TEXT, "use WhatsApp Web"))
        ).click()

        if first_iteration:
            print("Waiting for QR code scan...")
            # Increased time for initial login
            time.sleep(20) 

        # Wait for message box to appear
        message_box = WebDriverWait(driver, 30).until(
            EC.presence_of_element_located((By.XPATH, "//div[@contenteditable='true'][@data-tab='10']"))
        )
        
        message_box.click()
        message_box.send_keys(message)
        message_box.send_keys("\n") 

        print(f"Message sent to {phone_number}")
    except Exception as e:
        print(f"Error sending message to {phone_number}: {e}")

if __name__ == "__main__":
    service = Service(ChromeDriverManager().install())
    options = webdriver.ChromeOptions()
    driver = webdriver.Chrome(service=service, options=options)

    try:
        first_iteration = True
        for phone_number in phone_numbers:
            send_whatsapp_message(driver, phone_number, message, first_iteration)
            first_iteration = False 
            time.sleep(10) # Safety delay
    finally:
        driver.quit()
