import pandas as pd 

df=pd.read_excel("raw_data.xlsx")

#column name standardize 
df.columns=(
    df.columns 
    .str.strip() 
    .str.lower()
    .str.replace(" ","_")
)

#convert invoice date 
df['invoicedate']=pd.to_datetime(df["invoicedate"],errors="coerce")

#remove rows without customer ID
df=df.dropna(subset=['customerid'])

#remove cancelled or returned order
df=df[df['quantity']>0]

#remove duplicate rows
df=df.drop_duplicates()

df.to_csv("clean_data.csv",index=False)

print("data cleaned")
print("data shape",df.shape)