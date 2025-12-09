from bs4 import BeautifulSoup
import requests, time

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

def clean_text(text):
    if not text: return ""
    return " ".join(text.split()).strip()

def scrape_jobs(url_parts):
    base_first, base_second = url_parts
    page, data = 1, []

    while True:
        url = f"{base_first}{page}{base_second}"
        r = requests.get(url, headers=headers)
        if r.status_code != 200: break

        soup = BeautifulSoup(r.text, "html.parser")
        job_list = soup.find("ul", class_="job-list")
        if not job_list: break

        jobs = job_list.find_all("li", class_="post-id")
        if not jobs: break

        for job in jobs:
            job_id = job.get("id","")

            title_elem = job.find("a", class_="titreJob")
            job_title = title_elem.get_text(strip=True) if title_elem else ""
            job_url = title_elem["href"] if title_elem else ""

            company_img = job.find("img", class_="photo")
            company_name = company_img["title"] if company_img else ""

            description, requirements = "", ""
            for info in job.find_all("div", class_="info"):
                icon = info.find("i")
                if not icon: continue
                classes = icon.get("class",[])
                if "fa-industry" in classes:
                    description = clean_text(info.get_text(strip=True))
                elif "fa-binoculars" in classes:
                    requirements = clean_text(info.get_text(strip=True))

            posted_date, end_date = "", ""
            date_info = job.find("em", class_="date")
            if date_info:
                date_text = date_info.get_text()
                date_parts = [p.strip() for p in date_text.split("|")[0].split() if p.strip()]
                if "du" in date_parts:
                    i = date_parts.index("du")
                    if i+1 < len(date_parts): posted_date = date_parts[i+1]
                if "au" in date_parts:
                    i = date_parts.index("au")
                    if i+1 < len(date_parts): end_date = date_parts[i+1]

            sector = []
            for li in job.find_all("li"):
                if "Secteur" in li.get_text():
                    sector = [a.get_text(strip=True) for a in li.find_all("a")]
                    break

            contract_type, remote_work = "", ""
            for li in job.find_all("li"):
                t = li.get_text()
                if "Type de contrat" in t:
                    contract_type = li.find("a").get_text(strip=True) if li.find("a") else ""
                    if "Télétravail" in t:
                        remote_parts = t.split("Télétravail :")
                        if len(remote_parts) > 1:
                            remote_work = remote_parts[1].strip()
                    break

            data.append({
                "id": job_id,
                "title": job_title,
                "company_name": company_name,
                "url": job_url,
                "company_description": description,
                "requirements": requirements,
                "posted_date": posted_date,
                "end_date": end_date,
                "sector": sector,
                "contract_type": contract_type,
                "remote_work": remote_work
            })

        time.sleep(8)
        page += 1
    return data
