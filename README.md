# PAN Lookup Tool

**Developer:** Om Pandey

This project is a **PAN (Permanent Account Number) Lookup Tool** built using **FastAPI**, **Jinja2 templates**, and **BeautifulSoup**. It allows users to enter a PAN number and retrieve associated business and registration details from the Nepal Inland Revenue Department (IRD) website.

---

## Features

* Search for PAN details using a simple web form.
* Displays:

  * PAN office information
  * PAN number
  * Business name (Nepali & English)
  * Contact information and address
  * Registration details (Income Tax, VAT, etc.)
  * Latest tax clearance information
* Handles cases where no data is found.
* Clean, responsive interface using basic CSS.

---

## Project Structure

```
pan-lookup/
│
├─ app/
│   └─ main.py           # FastAPI application
│
├─ templates/
│   ├─ index.html        # Search form page
│   └─ result.html       # PAN result page
│
├─ static/
│   └─ style.css         # CSS for styling the pages
│
├─ README.md             # Project documentation
└─ requirements.txt      # Python dependencies
```

---

## Requirements

* Python 3.11+
* FastAPI
* Uvicorn
* Requests
* BeautifulSoup4 (bs4)

Install dependencies using:

```bash
pip install fastapi uvicorn requests beautifulsoup4 jinja2
```

---

## Setup & Running

1. **Clone the repository**:

```bash
git clone https://github.com/ompandey07/pan_scrapper_python
cd pan-lookup
```

2. **Run the FastAPI server**:

```bash
uvicorn app.main:app --reload
```

3. **Open the app in your browser**:

Go to [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## How It Works

1. User enters a PAN number in the search form (`index.html`).
2. FastAPI `/search` endpoint receives the PAN via a POST request.
3. The backend uses `requests` and `BeautifulSoup` to:

   * Get a CSRF token from IRD’s PAN search page
   * Submit the PAN search request to IRD’s API
4. The JSON response is parsed and rendered on `result.html`.
5. If no data is found, a message “No details found” is displayed.

---

## Usage

1. Enter a valid PAN number in the search box.
2. Click **Search**.
3. View detailed information about the PAN, including:

   * Office details
   * Business name
   * Address
   * Registration information
   * Tax clearance status
4. Use **Search Again** button to return to the main page.

---

## Notes

* The app scrapes the IRD website, so changes to the IRD site may break the tool.
* The CSRF token is required for POST requests; the tool automatically fetches it.
* Ensure stable internet connection for API calls to work.

---

## Developer

**Om Pandey**
Email: [iamompandey.it@gmail.com](mailto:iamompandey.it@gmail.com)
GitHub: [https://github.com/ompandey07](https://github.com/ompandey07)
