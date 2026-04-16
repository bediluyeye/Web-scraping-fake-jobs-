import requests
from bs4 import BeautifulSoup
import pandas as pd

URL = "https://realpython.github.io/fake-jobs/"
    
response = requests.get(URL)
html = response.text

soup = BeautifulSoup(html, "html.parser")

jobs = soup.find_all("div", class_="card-content")
data = []

for job in jobs:
    title_element = job.find("h2", class_="title")
    company_element = job.find("h3", class_="company")
    location_element = job.find("p", class_="location")

    link_element = job.find_all('a')[1]

    title = title_element.text.strip()
    company = company_element.text.strip()
    location = location_element.text.strip()
    job_url = link_element['href']

    data.append([
        title,
        company,
        location,
        job_url
    ])

df = pd.DataFrame(data, columns=["Title", "Company", "Location", "URL"])
df.to_csv("fake_jobs.csv", index=False)
pd.set_option('display.max_columns', None)
print(df.head(5))