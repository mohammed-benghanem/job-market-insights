import time, pandas as pd
from src.scraping.rekrute_scraper import scrape_jobs
from src.scraping.rekrute_archive_scraper import scrape_jobs_old
from src.scraping.emploi_archive_scraper import scrape_jobs_web_archive
from src.utils.io_helpers import DATA_RAW, save_csv

def run_scraping():
    urls_rekrute = [
        ("https://www.rekrute.com/offres.html?p=", "&s=3&o=1&sectorId%5B0%5D=24"),
    ]
    urls_rekrute_old = [
        ("https://web.archive.org/web/20181109202217/http://www.rekrute.com:80/offres.html?s=3&p=",
         "&o=1&sectorId[0]=24"),
    ]
    urls_emploi_old = [
        "https://web.archive.org/web/20230321235536/https://www.emploi.ma/recherche-jobs-maroc?f%5B0%5D=im_field_offre_metiers%3A31"
    ]

    data1=[]
    for u in urls_rekrute:
        time.sleep(5); data1 += scrape_jobs(u)

    data2=[]
    for u in urls_rekrute_old:
        time.sleep(5); data2 += scrape_jobs_old(u)

    data3=[]
    for u in urls_emploi_old:
        time.sleep(5); data3 += scrape_jobs_web_archive(u)

    df1, df2, df3 = pd.DataFrame(data1), pd.DataFrame(data2), pd.DataFrame(data3)

    save_csv(df1, DATA_RAW/"rekrute_current.csv")
    save_csv(df2, DATA_RAW/"rekrute_archive.csv")
    save_csv(df3, DATA_RAW/"emploi.csv")

    return df1, df2, df3

if __name__ == "__main__":
    run_scraping()
