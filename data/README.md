# Source data

Download [Huawei Social Network Data](https://www.kaggle.com/datasets/andrewlucci/huawei-social-network-data) and extract the original workbooks into `data/raw/`:

- `Facebook_Data.xlsx`
- `Twitter_Data.xlsx`
- `Instagram_Data.xlsx`

Each workbook contains a 1,000 × 1,000 binary adjacency matrix plus row/column identifiers. The supplied matrices are symmetric and have no self-loops. The repository excludes raw data and names because the redistribution terms and provenance of individual labels have not been independently verified. Refer to the source for terms and context. Use the `HUAWEI_DATA_DIR` environment variable if the files are stored elsewhere.
