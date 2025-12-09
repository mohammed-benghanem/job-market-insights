from bs4 import BeautifulSoup
import requests, time, re

headers = {"User-Agent":"Mozilla/5.0"}

def scrape_jobs_old(url_parts):
    base_first, base_second = url_parts
    page, all_jobs = 1, []

    while True:
        url = f"{base_first}{page}{base_second}"
        r = requests.get(url, headers=headers, timeout=30)
        if r.status_code != 200: break

        soup = BeautifulSoup(r.text, "html.parser")
        job_list_ul = soup.find("ul", class_="job-list job-list2")
        if not job_list_ul: break

        jobs_elem = job_list_ul.find_all("li")
        if not jobs_elem: break

        for job_li in jobs_elem:
            job = {}

            title_tag = job_li.find("h2")
            if title_tag:
                a = title_tag.find("a")
                if a:
                    job["title"] = a.get_text(strip=True)
                    href = a["href"]
                    job["url"] = href if href.startswith("http") else f"http://www.rekrute.com{href}"

            date_info = job_li.find("em", class_="date")
            if date_info:
                spans = date_info.find_all("span")
                if len(spans)>=2:
                    job["posted_date"] = spans[0].get_text(strip=True)
                    job["end_date"] = spans[1].get_text(strip=True)

                txt_full = date_info.get_text(" ", strip=True)
                m = re.search(r"Postes proposés:\s*(\d+)", txt_full)
                job["number_of_positions"] = m.group(1) if m else ""

            info_divs = job_li.find_all("div", class_="info")
            for info_div in info_divs:
                icon = info_div.find("i")
                icon_class = " ".join(icon["class"]) if icon else ""

                if "fa-info-circle" in icon_class:
                    sector_li = info_div.find("li", string=lambda t: t and "Secteur d'activité" in t)
                    if sector_li and sector_li.find("a"):
                        job["sector"] = sector_li.find("a").get_text(strip=True)

                    function_li = info_div.find("li", string=lambda t: t and "Fonction" in t)
                    if function_li:
                        funcs = [a.get_text(strip=True) for a in function_li.find_all("a")]
                        job["function"] = ", ".join(funcs)

                elif "fa-industry" in icon_class:
                    span = info_div.find("span")
                    job["company_description"] = span.get_text(strip=True) if span else ""

                elif "fa-binoculars" in icon_class:
                    span = info_div.find("span")
                    job["requirements"] = span.get_text(strip=True) if span else ""

            if job:
                all_jobs.append(job)

        time.sleep(8)
        page += 1
    return all_jobs
