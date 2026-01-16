# WhatsApp Message Sender (Selenium Automation)

This Python script uses **Selenium** to automatically send WhatsApp messages to a list of phone numbers via the [WhatsApp Web API](https://api.whatsapp.com/send/). It is intended for **local testing and development only**.

> ⚠️ **Important**: This tool requires manual QR code scanning on first use and **should not be used for spam or unauthorized messaging**. Always comply with WhatsApp’s [Terms of Service](https://www.whatsapp.com/legal/terms-of-service) and local laws.

---

## ✨ Features

- Sends a pre-defined message to multiple phone numbers.
- Uses WhatsApp’s official `api.whatsapp.com/send` endpoint.
- Automatically handles navigation and message input via Chrome.
- Supports easy configuration via simple variables at the top of the script.

---

## 🛠️ Requirements

- Python 3.7+
- Google Chrome installed
- The following Python packages:
  - `selenium`
  - `webdriver-manager`

Install dependencies with:

```bash
pip install selenium webdriver-manager

```
## 📄 Configuration

Before running the script, update the following section in the code:

```python
# --- CONFIGURATION ---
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

```
## ▶️ How to Run

1. Save the script (e.g., as `whatsapp_sender.py`).
2. Open a terminal in the same directory.
3. Run the script:
4. On first run, **scan the QR code** in the opened Chrome window within 20 seconds.
5. The script will then send the message to each number in the list with a 10-second delay between messages.

---

### ⚠️ Limitations & Notes

- **Manual QR Login Required**: The script is not fully headless — you must scan the QR code manually on the first run.
- **Not for Bulk/Commercial Use**: WhatsApp may block accounts for automated or bulk messaging.
- **Rate Limiting**: Adding delays (`time.sleep`) helps avoid detection; do not remove them.
- **Chrome Only**: Currently configured for Chrome via [webdriver-manager](https://pypi.org/project/webdriver-manager/).

## 👤 Author

**Isuru Dulakshana**  
*For educational and internal use only.*
