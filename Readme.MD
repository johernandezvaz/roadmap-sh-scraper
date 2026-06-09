# Job Listings Scraper

This project is a Python-based web scraper that extracts job postings from the Fake Python Jobs website and saves them to a CSV file.

This project is based on the roadmap.sh project: [Job Listings Scraper](https://roadmap.sh/projects/job-listings-scraper).

## What the Project Does
The script sends a request to the Fake Python Jobs website, parses the HTML structure of the page, extracts details (Job Title, Company, Location, and URL) for the job cards, and saves this information into a CSV file named `output.csv`.

## Libraries Used
- **`requests`**: Used to fetch the HTML contents of the webpage.
- **`beautifulsoup4` (imported as `bs4`)**: Used to parse and navigate the HTML document structure.
- **`csv`**: A built-in Python module used to write the structured data into a CSV file.

## Scraping Logic Step-by-Step
1. **Fetch Web Page**: The script uses `requests.get()` to send an HTTP GET request to `https://realpython.github.io/fake-jobs/`.
2. **Response Check**: It checks if the response was successful. If successful, it prints `"Request made successfully"`. If not, it raises an `Exception` with the status code.
3. **Print HTML**: The full HTML page source text is printed to the console using `print(response.text)`.
4. **Parse HTML**: The HTML content is parsed into a BeautifulSoup object using the `"html.parser"`.
5. **Extract Job Titles**: The script finds all elements with the class `title is-5` and appends their text content to the `job_title` list.
6. **Extract Company Names**: It finds all elements with the class `subtitle is-6 company` and appends their text content to the `company` list.
7. **Extract Locations**: It finds all elements with the class `location`, strips leading/trailing whitespace, and appends the values to the `locations` list.
8. **Extract URLs**: It finds all elements with the class `card-footer-item`, gets their `href` attributes, and appends them to the `urls` list.
9. **Write to CSV**: It opens a file named `output.csv` for writing, writes the headers `["Title", "Company", "Location", "Url"]`, and uses `zip()` to combine the extracted lists before writing each row to the CSV file.

## How to Run
To execute the scraper, run the Python script from your terminal:

```bash
python scraper.py
```

Or if you are using the local virtual environment:

```bash
.venv\Scripts\python scraper.py
```