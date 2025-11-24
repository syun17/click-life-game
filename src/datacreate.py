import pandas as pd
def create_data():
    df = pd.read_csv('./data/nikkei_dow_average.csv')
    df['日付'] = pd.to_datetime(df['日付'])
    df['年'] = df['日付'].dt.year
    df['月'] = df['日付'].dt.month
    df['終値'] = df['終値'].str.replace(',', '')
    df = df.astype({'終値': float})
    df['変化率'] = df['変化率'].str.replace('%', '')
    df = df.astype({'変化率': float})
    df = df[['年', '月', '終値', '変化率']]
    return df
if __name__ == "__main__":
    df = create_data()
    print(df.head())