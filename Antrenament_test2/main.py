import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import sklearn as sk

from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

df_calitateAerTari=pd.read_csv("data_in/CalitateaAeruluiTari.csv")
df_coduriTari=pd.read_csv("data_in/CoduriTari.csv")

# CERINTA 1
indicatori=['Air_quality_Carbon_Monoxide', 'Air_quality_Ozone', 'Air_quality_Nitrogen_dioxide', 'Air_quality_Sulphur_dioxide','Air_quality_PM2.5','Air_quality_PM10']
cv=(df_calitateAerTari[indicatori].std()/df_calitateAerTari[indicatori].mean()).round(3)
cv.index.name='Indicator'
cv.name='CV'
cv.to_csv('data_out/Cerinta1.csv')

# CERINTA 2
df=pd.merge(df_calitateAerTari, df_coduriTari, on='CountryId')
df=df.groupby(['Continent'])[indicatori]
cv_continente=df.std()/df.mean()
df=pd.DataFrame({
'Indicator': cv_continente.idxmax(axis=1),
'CV': cv_continente.max(axis=1)
})
df.to_csv('data_out/Cerinta2.csv')