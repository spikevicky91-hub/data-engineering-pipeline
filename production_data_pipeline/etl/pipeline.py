import requests
import pandas as pd

def extract():
    url = "https://jsonplaceholder.typicode.com/posts"
    data = requests.get(url).json()
    df = pd.DataFrame(data)
    return df

def transform(df):
    df['processed_at'] = pd.Timestamp.now()
    return df

def load(df):
    print("Load to Snowflake placeholder")

if __name__ == "__main__":
    df = extract()
    df = transform(df)
    load(df)
