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

# CERINTA 3 - PCA
lista_val_numerice=['Air_quality_Carbon_Monoxide','Air_quality_Ozone','Air_quality_Nitrogen_dioxide','Air_quality_Sulphur_dioxide','Air_quality_PM2.5','Air_quality_PM10']
df=df_calitateAerTari.loc[:, lista_val_numerice]
# standardizare date
scaler=StandardScaler()
df=scaler.fit_transform(df)
# aplicare pca si afisare variante
pca=PCA()
pca.fit(df)
variante=pca.explained_variance_
print("\nVariantele componentelor principale:\n", variante)

# CERINTA 4
scoruri=pca.transform(df).round(3)
col_pca=['C1','C2','C3','C4','C5', 'C6']
etichete_tari=df_calitateAerTari['CountryId']
df_scoruri=pd.DataFrame(data=scoruri,index=etichete_tari,columns=col_pca)
df_scoruri.to_csv('data_out/scoruri.csv')

# CERINTA 5
plt.figure(figsize=(10,10))
plt.scatter(df_scoruri['C1'], df_scoruri['C2'], color='blue')
for i in range(len(df_scoruri)):
    plt.text(df_scoruri['C1'].iloc[i], df_scoruri['C2'].iloc[i], df_scoruri.index[i])

plt.axhline(y=0, color='black')
plt.axvline(x=0, color='black')
plt.title('Graficul scorurilor în primele două axe principale.')
plt.xlabel('C1')
plt.ylabel('C2')
plt.show()

# ordonez lista de variabile discriminante descrescator
# 0.9, 0.8, 0.75, 0.5, 0.3, 0.2, 0.05
# puterea totala de discriminare=suma var=3.5
val_proprii=np.array([0.9, 0.8, 0.75, 0.5, 0.3, 0.2, 0.05])
procent_cumulat=np.cumsum(val_proprii)/np.sum(val_proprii)
nr_min=np.argmax(procent_cumulat>0.90)+1
print('Nr minim de variabile discriminante este: ', nr_min)