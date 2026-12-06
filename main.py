# -----------------------------------------------------------
# collect second-level-urls
# -----------------------------------------------------------

import slu_collector

min_delay = 36 # interval between the collection
slu_collector.collect_second_level_urls(min_delay=min_delay)



# -----------------------------------------------------------
# get article text
# -----------------------------------------------------------

import text_collector

out_txt_file = r'E:\TextCorpus\corpus_g.txt'# output text-file name
text_collector.collect_article_text(out_txt_file)