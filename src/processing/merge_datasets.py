import pandas as pd

def merge_dfs(dfs):
    all_columns=list(set().union(*[df.columns for df in dfs]))
    std=[]
    for df in dfs:
        d=pd.DataFrame(columns=all_columns)
        for c in all_columns:
            if c in df.columns:
                d[c]=df[c]
        std.append(d)
    return pd.concat(std, ignore_index=True)
