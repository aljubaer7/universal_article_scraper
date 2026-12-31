import requests
from bs4 import BeautifulSoup
import sqlite3

import os
from dotenv import load_dotenv
load_dotenv()

output_dir = os.getenv('EXPORT_DIR')
saved_html_path = os.getenv('SAVED_HTML_PATH')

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
            response = session.get(url, timeout=self.timeout)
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

    def get_saved_soup(self, url, path):
        db = 'saved_soup.db'
        db_path = os.path.join(path, db)
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        query = f"select file_name from saved_soup where url=?"
        cursor.execute(query, (url,))

        file_name = cursor.fetchall()
        if file_name:
            file_name = file_name[0][0]
            html_file_path = os.path.join(saved_html_path, file_name)
            
            with open(html_file_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            soup = BeautifulSoup(html_content, 'lxml')
            for tag in soup(avoid_tags):
                tag.decompose()
            return soup
        else:
            return None
