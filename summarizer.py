from newspaper import Article
from transformers import pipeline, AutoTokenizer
import os, requests
from fastapi import FastAPI

summarizer = pipeline("summarization" , model = "facebook/bart-large-cnn")

tokenizer = AutoTokenizer.from_pretrained("facebook/bart-large-cnn")


def summarize(url):
    article = Article(url)

    article.download()
    article.parse()

    all_text = article.text#gives us all the text of the article

    chunk_size = 900# the max tokens that can be entered in one go is 1024 so we set the limit a little behind that

    tokens = tokenizer.encode(all_text , truncation = False)# tokenize the whole text

    chunks = []

    for i in range(0,len(tokens) , chunk_size):# every 900 tokens will form a chunk
        chunk_tokens = tokens[i:i+chunk_size]# so 0-900 is one chunk, then 901 - 1801, then 1802 - 2702 and so on

        chunk_text = tokenizer.decode(chunk_tokens , skip_special_tokens = True)# once we get a chunk of tokens, we detokenize to get the words back out of it

        chunks.append(chunk_text)# each elem in the chunks array is the detokenized text 
    
    #chunk_num = len(chunks)

    chunk_summaries = []

    for chunk in chunks:
        result = summarizer(chunk , max_length = 100 , min_length = 30 , do_sample = False)#summarizing each chunk

        chunk_summaries.append(result[0]["summary_text"])# each elem of the chunk summaries array will hold THAT chunks' summary

    combined_summary = " ".join(chunk_summaries)# combine all the summary elems into one joint summary

    final_summary = summarizer(combined_summary , max_length = 150 , min_length = 50 , do_sample = False)# final summary on the joint summary thing

    return(final_summary[0]["summary_text"])

app = FastAPI()

api_key = os.getenv("RAPIDAPI_KEY")

url = "https://real-time-news-data.p.rapidapi.com/search"

@app.get("/")
def default():
    return{"message":"Enter the search query, limit and country"}

@app.get("/news/{query}")
def summary(query:str , limit:int = 5, country:str = "US"):

    querystring = {
        "query":query,
        "limit":limit,
        "country":country,
        "lang":"en",
    }

    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi_host":"real-time-news-data.p.rapidapi.com"
    }

    response = requests.get(url, headers=headers , params=querystring)
    response.raise_for_status()

    output = response.json()

    output_arr = output.get("data")
    title_arr:list[str] = []
    summary_arr:list[str] = []

    for i in range(len(output_arr)):
        title_arr.append(output_arr[i].get("title"))
        link = output_arr[i].get("link")
        try:
            summary_arr.append(summarize(link))
        except Exception:
            summary_arr.append("Unable to summarize article")

    final_output = []

    for i in range(len(title_arr)):
        new_dict = {
            "title":title_arr[i],
            "summary": summary_arr[i],
        }
        final_output.append(new_dict)
    
    return(final_output)
        