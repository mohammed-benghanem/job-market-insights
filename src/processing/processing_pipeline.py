import pandas as pd
from src.utils.io_helpers import DATA_RAW, DATA_INTERIM, DATA_PROCESSED, save_csv
from src.processing.merge_datasets import merge_dfs
from src.processing.data_quality import remove_high_null_rows, remove_null_essential_columns
from src.processing.feature_extraction import apply_all_extractions

def run_processing():
    df1=pd.read_csv(DATA_RAW/"rekrute_current.csv")
    df2=pd.read_csv(DATA_RAW/"emploi.csv")
    df3=pd.read_csv(DATA_RAW/"rekrute_archive.csv")

    merged=merge_dfs([df1,df2,df3])
    save_csv(merged, DATA_INTERIM/"merged_jobs.csv")

    cleaned=remove_high_null_rows(merged, 0.8)
    processed=apply_all_extractions(cleaned)
    processed=remove_null_essential_columns(processed, ("title",))

    save_csv(processed, DATA_PROCESSED/"cleaned_merged_jobs.csv")
    save_csv(processed, DATA_PROCESSED/"merged_jobs_final.csv")
    return processed

if __name__=="__main__":
    run_processing()
