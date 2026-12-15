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
#aggregate functions: min() max() median() mode() mean() sum() count()
print(titanic_data.groupby(['Sex'])['Age'].mean())
print(titanic_data.groupby(['Sex','Pclass'])['Age'].mean())

print(titanic_data['Name'].head())
print(titanic_data.iloc[0:5:1,2])
titanic_data.iloc[0:5:1,2] = 'Yusuf'
print(titanic_data.iloc[0:5:1,2])
titanic_data['Discounted Price'] = titanic_data['Fare']*0.9
titanic_data['Discount'] = titanic_data['Fare']-titanic_data['Discounted Price']
print(titanic_data)
titanic_data.to_csv('titanic_new.csv')
titanic_data.rename(columns={'Pclass':'Class'},inplace=True)
print(titanic_data)
print(titanic_data['Age'].mean())
print(titanic_data['Age'].median())
print(titanic_data.agg({'Age':['mean','median'],'Fare':['max','min']}))
print(titanic_data.groupby(['Class'])['Class'].count())
print(titanic_data.sort_values(by='Age',ascending=False))
#operations on text data
titanic_data['Name'] = titanic_data['Name'].str.upper()
print(titanic_data)
titanic_data['Surname'] = titanic_data['Name'].str.split(' ').str.get(-1)
print(titanic_data)