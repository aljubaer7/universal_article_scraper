import random
import pandas as pd
from datetime import datetime

import processor as pr
import fetch_url
fetcher = fetch_url.UrlFetcher()

import os
from dotenv import load_dotenv
load_dotenv()

def collect_article_text(out_txt_file):

    # input-url text-file name
    in_text_file = r'data\second_level_urls.txt'

    # tags and parameters
    tags = ['div', 'span', 'article', 'section', 'form', 'main']
    parameters = {
        'min_text_lines': 4,
        'avg_line_len': 110,
        'min_text_length': 1050,
        'max_line_len_p': 45,
        'max_tdot': 3,
        'max_colon': 12,
        'min_sent_score': 0.63
    }

    # load input-urls
    sec_level_url = open(in_text_file, 'r', encoding='utf-8').read().split()
    l = len(sec_level_url)
    random.shuffle(sec_level_url)

    # clear duplicates
    df = pd.DataFrame({'urls': sec_level_url})
    df = df.drop_duplicates(subset='urls')
    # exclude visited urls
    output_dir = os.getenv('EXPORT_DIR')
    visited_urls_file = os.path.join(output_dir, 'visited_urls.txt')
    visited_urls = open(visited_urls_file, 'r', encoding='utf-8').read().split()
    df = df[~df['urls'].isin(visited_urls)]
    sec_level_url = df['urls'].to_list()
    print(f'{datetime.now():%d.%m.%yT%H:%M:%S} INFO:  {len(sec_level_url)} unique urls ({l}) found!')


    # main loop
    ic = 0
    error = 0
    passed = 0

    for url in sec_level_url:
        soup = fetcher.getbybs(url)
        if soup.status_code.text != '200':
            error += 1
        else:
            error = 0
            if soup.title:
                title = soup.title.text.strip().split('|')[0].split(' - ')[0].strip()
                # main process----------------------------------------------------/
                text = pr.SearchByAttributes(soup, tags, parameters=parameters)
                text_lines, df = text.loop_attributes()
                if text_lines:
                    pr.save_text(url, title, text_lines, df, out_txt_file)
                    passed += 1
                # end process----------------------------------------------------/

            with open(visited_urls_file, 'a', encoding='utf-8') as f:
                f.write(f'{url}\n')

        if error == 5:
            print(f'\n{datetime.now():%d.%m.%yT%H:%M:%S} INFO:  5 consecutive errors!!')
            break
        ic += 1
        print(f'\r{datetime.now():%d.%m.%yT%H:%M:%S} INFO:  Visiting urls {ic}/{len(sec_level_url)}. Success rate {round((passed/ic)*100, 1)}%', end='')

if __name__ == '__main__':
    corpus = 'corpus_g.txt'
    output_dir = os.getenv('EXPORT_DIR')
    out_corpus_file = os.path.join(output_dir, corpus)
    collect_article_text(out_corpus_file)
