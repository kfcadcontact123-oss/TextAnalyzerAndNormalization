TEXT PREPROCESSING PIPELINE USING PYTHON

(BẢN TIẾNG VIỆT Ở PHÍA TRÊN - ENGLISH VERSION BELOW)

PHIÊN BẢN TIẾNG VIỆT

-GIỚI THIỆU

Đây là mini project NLP thứ hai của mình sau project Email Extractor.

Project xây dựng một pipeline tiền xử lý văn bản theo kiến trúc module, mô phỏng cách tổ chức của một dự án NLP thực tế.

Chương trình đọc dữ liệu từ một file văn bản, sau đó thực hiện toàn bộ quá trình tiền xử lý trước khi sinh ra báo cáo thống kê.

Pipeline bao gồm:

1. Text Cleaning
2. Text Normalization
3. Tokenization
4. Stopwords Removal
5. Word Frequency Analysis
6. Vocabulary Statistics

Project chỉ sử dụng các kiến thức cơ bản của NLP, chưa sử dụng Machine Learning hay Deep Learning.

-KIẾN TRÚC THƯ MỤC CỦA PROJECT

Project_2_Preprocessing/

│

├── data/
│   ├── raw/
│   │     sample.txt
│   │
│   └── processed/
│         results.txt
│
├── src/
│   ├── main.py
│   ├── preprocessing.py
│   ├── tokenizer.py
│   └── statistic.py
│
├── requirements.txt
├── .gitignore
└── README.md

-MODULES

a.preprocessing.py

Thực hiện các bước tiền xử lý:

1. Lowercase (in thường toàn bộ văn bản)
2. Remove Special Characters (loại bỏ ký tự đặc biệt)
3. URL Normalization (chuẩn hóa URL)
4. Email Normalization (chuẩn hóa Email)
5. Number Normalization (chuẩn hóa số như số điện thoại, tiền tệ,...)

Ví dụ:

Input
"""
Hello!!!

My email is abc@gmail.com
"""

Output

"""
hello

my email is <EMAIL>
"""


b.tokenizer.py

Tokenize văn bản bằng NLTK. 
(có thể hiểu Tokenize là việc tách một văn bản thành một dạng tách từ, ngữ âm,...)

Ví dụ:

"""
hello my email
"""

↓

["hello","my","email"]

c.statistic.py

Bao gồm các hàm:

1. Word Frequency (đếm số lần xuất hiện của một từ)
2. Remove Stopwords (loại bỏ các từ xuất hiện nhiều nhưng ít có ý nghĩa ngữ cảnh)
3. Vocabulary Size (đếm số lượng từ vựng xuất hiện trong văn bản)

d.main.py

Điều khiển toàn bộ pipeline:

Read File (đọc file)

↓

Preprocessing (tiền xử lý)

↓

Tokenization (token hóa một văn bản)

↓

Stopwords Removal (bỏ các từ xuất hiện nhiều nhưng ít ý nghĩa ngữ cảnh)

↓

Word Frequency (đếm số lần xuất hiện của các từ)

↓

Vocabulary Statistics (thống kê số lượng từ vựng)

↓

Generate Report (tạo ra một bản báo cáo)

↓

Write File (ghi đè file)


-FEATURES

Project hiện hỗ trợ:

1. Read text file
2. Text cleaning
3. Text normalization
4. Email normalization
5. URL normalization
6. Number normalization
7. Tokenization
8. Stopwords removal
9. Vocabulary statistics
10. Top words
11. Report generation

-HOW TO RUN - CÁCH CHẠY

Cài đặt thư viện: (sử dụng bash hoặc terminal)

"pip install -r requirements.txt"


Sau đó tải dữ liệu của NLTK (trong file python) như sau:
import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")
```

Chạy chương trình trong bash hoặc terminal:
"python src/main.py"


-SAMPLE OUTPUT (OUTPUT MẪU):


======== REPORT ========

Original Text
...

Clean Text
...

Tokens
...

Without Stopwords
...

Top Words
...

Vocabulary Size
...

- NHỮNG THỨ MÌNH ĐÃ HỌC ĐƯỢC:

Thông qua project này mình đã thực hành:

1. Python Modules (các mảnh ghép liên quan python)
2. File Handling (xử lý file)
3. Regular Expressions (Regex)
4. String Processing (xử lý xâu ký tự)
5. Text Cleaning (làm sạch văn bản)
6. Tokenization (token hóa)
7. Stopwords Removal (loại bỏ từ ít nghĩa ngữ cảnh)
8. Dictionary (từ điển)
9. Set (tập hợp)
10. Sorting (Sắp xếp)
11. Lambda Function (hàm Lambda)
12. Vocabulary Analysis (Phân tích từ vựng)
13. NLP Pipeline Design (thiết kế pipeline của NLP)


-FUTURE IMPROVEMENTS - CẢI THIỆN TRONG TƯƠNG LAI

Trong tương lai mình muốn mở rộng project bằng cách:

1. Stemming
2. Lemmatization
3. POS Tagging
4. Named Entity Recognition
5. TF-IDF
6. Word2Vec
7. Spam Detection
8. Sentiment Analysis


- CONCLUSION - KẾT LUẬN

Đây là project giúp mình xây dựng một pipeline tiền xử lý văn bản hoàn chỉnh theo hướng của các dự án NLP thực tế.

Pipeline này có thể tái sử dụng cho hầu hết các bài toán NLP như Spam Detection, Sentiment Analysis, Text Classification và Chatbot.





-ENGLISH VERSION

-INTRODUCTION

This is my second NLP project after the Email Extractor project.

The goal of this project is to build a reusable text preprocessing pipeline following a modular architecture commonly used in real-world NLP applications.

The pipeline includes:

1. Text Cleaning
2. Text Normalization
3. Tokenization
4. Stopwords Removal
5. Word Frequency Analysis
6. Vocabulary Statistics

No Machine Learning or Deep Learning models are used in this project.


- PROJECT STRUCTURE


Project_2_Preprocessing/

├── data/
│   ├── raw/
│   └── processed/
│
├── src/
│   ├── main.py
│   ├── preprocessing.py
│   ├── tokenizer.py
│   └── statistic.py
│
├── requirements.txt
├── .gitignore
└── README.md

-FEATURES

The current version supports:

1. Reading text files
2. Text cleaning
3. Text normalization
4. Email normalization
5. URL normalization
6. Number normalization
7. Tokenization
8. Stopwords removal
9. Vocabulary statistics
10. Word frequency analysis
11. Report generation



-HOW TO RUN

Install dependencies using bash or terminal:

"pip install -r requirements.txt"


Download NLTK resources using a python file as follow:

import nltk

nltk.download("punkt")
nltk.download("punkt_tab")
nltk.download("stopwords")

Run the project using bash or terminal:


"python src/main.py"



-WHAT I LEARNED

Through this project I practiced:

1. Python Modules
2. File Handling
3. Regular Expressions
4. String Processing
5. Text Cleaning
6. Tokenization
7. Stopwords Removal
8. Dictionary
9. Set
10. Sorting
11. Lambda Functions
12. Vocabulary Analysis
13. NLP Pipeline Design



-FUTURE IMPROVEMENTS

Future ideas include:

1. Stemming
2. Lemmatization
3. POS Tagging
4. Named Entity Recognition
5. TF-IDF
6. Word2Vec
7. Spam Detection
8. Sentiment Analysis


-FINAL THOUGHTS

This project serves as a reusable preprocessing pipeline for many NLP tasks.

It provides a solid foundation before moving to classical NLP algorithms and modern Transformer-based models.