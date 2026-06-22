import pandas as pd 
import requests
from bs4 import BeautifulSoup




headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.36'}



url ="https://internshala.com/internships/internship-in-delhi/"
webpage = requests.get(url,headers = headers).text
soup = BeautifulSoup(webpage,"lxml")
print(soup)