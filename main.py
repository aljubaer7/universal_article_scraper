import os
from dotenv import load_dotenv
load_dotenv()


# -----------------------------------------------------------
# output file name & directory setup
# -----------------------------------------------------------

corpus = 'corpus_g.txt'
output_dir = os.getenv('EXPORT_DIR')
out_corpus_file = os.path.join(output_dir, corpus)


# -----------------------------------------------------------
# collect second-level-urls
# -----------------------------------------------------------

import slu_collector

min_delay = 36 # interval between collections
slu_collector.collect_second_level_urls(min_delay=min_delay)


# -----------------------------------------------------------
# get article text
# -----------------------------------------------------------

import text_collector
text_collector.collect_article_text(out_corpus_file)