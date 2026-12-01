import numpy, pandas
titanic_data = pandas.read_csv('titanic.csv')
print(titanic_data)
print(titanic_data.columns)
print(titanic_data.head())
print(titanic_data.tail())
titanic_data.info()
print(titanic_data.shape)
print(titanic_data.size)
print(titanic_data.ndim)

print(titanic_data["Survived"])
print(titanic_data[['Name','Age']])
print(titanic_data['Age'].mean())
print(titanic_data[['Age','Sex']][(titanic_data['Age'] > 30) & (titanic_data['Sex'] == 'male')])
print(titanic_data.iloc[5:10:1,3:7:2])
print(titanic_data.loc[(titanic_data['Age'] > 30) & (titanic_data['Sex'] == 'male'),['Name','Age','Sex']])

print('Survived:',len(titanic_data.iloc[titanic_data['Survived'] == 1]))
print('Not Survived:',len(titanic_data.iloc[titanic_data['Survived'] == 0]))

print(titanic_data['Survived'].value_counts())
print(titanic_data['Sex'].value_counts())
print(titanic_data[['Survived','Sex']].value_counts())

print(titanic_data.loc[titanic_data['Sex'] == 'male']['Age'].max())
print(titanic_data.loc[(titanic_data['Sex'] == 'male') & (titanic_data['Age'] < 1),['Name','Age','Sex']])

print(titanic_data.groupby(['Sex'])['Age'].mean())
print(titanic_data.groupby(['Sex','Pclass'])['Age'].mean())