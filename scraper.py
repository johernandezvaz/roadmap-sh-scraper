import requests
from bs4 import BeautifulSoup
import csv

response = requests.get("https://realpython.github.io/fake-jobs/")

if response:
    print("Request made successfully")
else:
    raise Exception(f"Request made failed: {response.status_code}")

print(response.text)

soup = BeautifulSoup(response.text, "html.parser")

job_title = []

for title in soup.find_all(class_="title is-5"):
    job_title.append(title.text)

company = []

for companies in soup.find_all(class_="subtitle is-6 company"):
    company.append(companies.text)

locations = []

for location in soup.find_all(class_="location"):
    locations.append(location.text.strip())

urls = []

for url in soup.find_all(class_="card-footer-item"):
    urls.append(url.get('href'))

with open('output.csv', 'w', newline='') as csvfile:
    writes = csv.writer(csvfile)
    writes.writerow(["Title", "Company", "Location", "Url"])

    for row in zip(job_title, company, locations, urls):
        writes.writerow(row)
