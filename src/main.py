from preprocessing import preprocess
from statistic import word_frequency
from statistic import remove_stopwords, vocabulary_size
from tokenizer import tokenize
base_dir = "D:/Chust/AI/Natural Language Processing/PROJECT/Project_2_Preprocessing"

import os
inp_path = os.path.join(base_dir, "data", "raw", "sample.txt")
out_path = os.path.join(base_dir,"data","processed", "results.txt")

from nltk.corpus import stopwords
stop_words = set(stopwords.words("english"))

with open(inp_path, "r", encoding = "utf-8") as file:
    text = file.read()
text_oup = preprocess(text)
text_oup_token = tokenize(text_oup)
text_oup_no_stop = remove_stopwords(text_oup_token, stop_words)

wfreq = word_frequency(text_oup_token)
vcab = vocabulary_size(text_oup_token)
report = f"""
======== REPORT ========
Original text
--------------
{text}

Clean text
---------------
{text_oup}

Tokens
---------------
{text_oup_token}
Without Stopwords
---------------
{text_oup_no_stop}

Top words
---------------
{wfreq}
Vocabulary size
---------------
{vcab}
"""

with open(out_path, "w", encoding = "utf-8") as output:
    output.write(report)