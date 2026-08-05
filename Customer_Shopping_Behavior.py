import pandas as pd
df=pd.read_csv('customer_shopping_behavior.csv')
print(df.head())
print(df.isnull)
print(df.describe(include='all'))
print(df.isnull().sum())
df['Review Rating']=df.groupby('Category') ['Review Rating'].transform (lambda x:x.fillna(x.median()))
print(df.isnull().sum())
df=df.rename(columns={'Purchase Amount (USD)':'purchase_amount'})
df.columns=df.columns.str.lower()
df.columns=df.columns.str.replace(' ','_')
# print(df.columns)
labels=['Young Adult','Adult','Middle_Age','Senior']
df['age_group']=pd.qcut(df['age'],q=4,labels= labels )
print(df[['age','age_group']].head(10))
                    # print(df['Frequency of Purchases'].head(10))
mapping_dic={
    'Fortnightly':14,
    'Weekly':7,
    'Annually':365,
    'Quarterly':90,
    'Monthly':30,
    'Every 3 Months':90,
    'Bi-Weekly':14
}
df['purchase_frequency_days']=df["frequency_of_purchases"].map(mapping_dic)
print(df[['frequency_of_purchases','purchase_frequency_days']].head(10))
print((df['discount_applied'] == df['promo_code_used']).all())
df = df.drop('promo_code_used', axis=1)
print(df.columns)
df.to_csv('Customer_Shopping.csv',index=False)