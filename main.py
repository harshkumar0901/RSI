import requests
from bs4 import BeautifulSoup

#User agent
"""header = {"user-agent":"Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.2903.86"}
r = requests.get("https://www.cardekho.com",headers=header)

with open("index.html","w",encoding="utf-8") as file:
    file.write(r.text)
    file.close()"""

file=open("index.html",'r',encoding="utf-8")
html_doc=file.read()
file.close()
soup = BeautifulSoup(html_doc,'html.parser')

#print(soup.prettify())
#gf bf porn videocall india masturbation
# Name and Price of all the Cars

head = soup.find_all('h2')
mons_div = []
mons_div = [x.parent for x in head] #List comprehension
mons_div = dict(zip(mons_div,head))

for i in mons_div:
    print("**",mons_div[i],"**")
    i = i.name
    for each in soup.select(i+" div.gsc_col-xs-12.holder.truncate"):
        print("Name :",each.contents[0].get_text(),"\tPrice :",each.select_one('.price').get_text())
        print('\n')
    print("\n")