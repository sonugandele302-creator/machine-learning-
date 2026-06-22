from pandas_profiling import ProfileReport
import pandas as pd 
df = pd.read_csv("MEN_SHOES.csv")

# prof = ProfileReport(df)
# prof.to_file(output_file = 'menshoes.html')

print(df)
df = df.drop(columns = ['Product_details'])

