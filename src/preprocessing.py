import re
def preprocess(text):
    text = text.strip()
    
    text = text.lower()

    text = re.sub(r"https?://\S+","<URL>", text)

    text = re.sub(r"[A-Za-z0-9-_+.%]+@[A-Za-z0-9-.]+\.[A-Za-z]{2,}", "<EMAIL>", text)
    #email sub
    text = re.sub(r"\d+","<NUMBER>", text)
    #phone sub
    text = re.sub(r"[^\w\s<>]","", text)

    return text