
import pandas as pd
from db_connection import get_connection

df = pd.read_csv("cleaned_queries.csv")

print(df.head())
