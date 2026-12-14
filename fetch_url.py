import os
import requests
from bs4 import BeautifulSoup

import sqlite3
conn = sqlite3.connect(r'E:\TextCorpus\saved_soup.db')
cursor = conn.cursor()

with open(r'data\headers.txt', 'r') as f:
    headers = eval(f.read())
avoid_tags = ['script', 'noscript', 'style', 'meta', 'link', 'aside', 'footer', 
              'img', 'figure', 'audio', 'video', 'cite', 'button', 'iframe', 'figcaption', 'svg', 'path', 'source']


class UrlFetcher:
    def __init__(self, timeout: int = 7):
        self.timeout = timeout
        
    def getbybs(self, url: str):
        session = requests.Session()
        session.headers.update(headers)
        try:
            response = session.get(url, timeout=self.timeout) # out
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "lxml")
                for tag in soup(avoid_tags):
                    tag.decompose()
                # add status_code
                status_tag = soup.new_tag('status_code')
                status_tag.string = str(response.status_code)
                soup.append(status_tag)
                return soup
            else:
                return BeautifulSoup(f'<status_code>{response.status_code}</status_code>', 'html.parser')
        except Exception as e:
            return BeautifulSoup(f'<status_code>11001</status_code><status>{e}</status>', 'html.parser')

    def get_saved_soup(url):
        query = f"select file_name from saved_soup where url='{url}'"
        cursor.execute(query)
        file_name = cursor.fetchall()
        if file_name:
            file_name = file_name[0][0]
            path = r'E:\TextCorpus\saved_soups'
            file_path = os.path.join(path, file_name)
            
            with open(file_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            soup = BeautifulSoup(html_content, 'lxml')
            for tag in soup(avoid_tags):
                tag.decompose()
            return soup
        else:
            return None
