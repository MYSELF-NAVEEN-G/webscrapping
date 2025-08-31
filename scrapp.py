import requests
from bs4 import BeautifulSoup
import mysql.connector
# import pandas as pd
url= "https://news.ycombinator.com/"
response = requests.get(url)
# with open (r"C:\Users\dhanu\Downloads\jobs _ Hacker News.html")as f:
soup = BeautifulSoup(response.text,"html.parser")
li = []
title =soup.find_all('span',class_="titleline")
rank =soup.find_all('span',class_="rank")
score=soup.find_all('span',class_="score")
user =soup.find_all('a',class_="hnuser")
time =soup.find_all('span',class_="age")
site =soup.find_all('span',class_="sitestr")
for t, r, s, u ,h,m in zip(title, rank, score, user,time,site):
    li.append((r.get_text(),t.get_text(),s.get_text(),u.get_text(), h.get_text(),m.get_text()))
# file= pd.DataFrame(li)
# file.to_excel("scrap.xlsx",index=False)
mydb = mysql.connector.connect(
    host = 'host',
    user = 'user',
    password ="password",
    database = 'mydatabase'
)
mycursor = mydb.cursor()
mycursor.execute("drop table news")
mycursor.execute('''create table if not exists news (
                 ranks varchar(50),
                 title text,
                 score varchar(200),
                 user varchar(100),
                 time varchar(50),
                 site varchar(200))''')

sql = "INSERT INTO news (ranks, title, score, user, time, site) VALUES (%s, %s, %s, %s, %s,%s)"

mycursor.executemany(sql,li)
mydb.commit()
# mydb.close()
# print("successfully stored")
print("top 5 ranked news")
mycursor.execute("select * from news limit 5")
data = mycursor.fetchall()
for x in data:
    print(x)