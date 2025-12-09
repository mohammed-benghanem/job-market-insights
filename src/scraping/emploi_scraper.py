from bs4 import BeautifulSoup
import requests

headers = {"User-Agent":"Mozilla/5.0"}

def scrape_jobs_web_archive(url):
    data=[]
    r = requests.get(url, headers=headers)
    if r.status_code != 200:
        return []

    soup = BeautifulSoup(r.text, "html.parser")
    jobs = soup.find_all("div", class_="job-description-wrapper")
    if not jobs: return []

    for job in jobs:
        title_elem = job.find("h5")
        title = title_elem.text.strip() if title_elem else ""

        recruiter = job.find("p", class_="job-recruiter")
        posted_date, company_name = "", ""
        if recruiter:
            parts = recruiter.text.strip().split("|")
            if len(parts)==2:
                posted_date, company_name = parts[0].strip(), parts[1].strip()

        desc_elem = job.find("div", class_="search-description")
        description = desc_elem.text.strip() if desc_elem else ""

        ps = job.find_all("p")
        Region = ""
        if len(ps) > 1:
            Region = ps[1].text.strip().split(":")[-1].strip()

        tags = job.find("div", class_="job-tags")
        Competence = tags.text.strip().split(":")[-1].strip() if tags else ""

        data.append({
            "title": title,
            "company_name": company_name,
            "description": description,
            "posted_date": posted_date,
            "Region": Region,
            "Competence": Competence
        })

    return data
