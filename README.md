
# News Article Summarizer

## Overview

This project retrieves real time news for the real-time news data API, extracts the article content from the source URL, and generates a concise summary using transformer-based NLP models.

The app automatically handles articles that go over the token limit through chunking and heirarchical summarization.

---

## Features

- Real time news retrieval
- Article extraction from URL
- Transformer based summarization
- Long-document chunking
- FastAPI structure
- RestAPI endpoint

---

## Tech stack

- Python
- FastAPI
- newspaper3k
- Hugging face transformers
- Pytorch
- external APIs

---

## How it works

1. User submits a search query, along with an optional limit and country
2. External news API returns relevant articles
3. Article URLs are extracted
4. newspaper3k downloads and parses the article content
5. The article text is converted into tokens
6. If the total amount of tokens go over the token limit for the transformer model, they are chunked into smaller sets of tokens that go within the token limit
7. Each chunk is detokenized back into words and summarized
8. Chunk summaries are all combined and re-summarized to provide the final summary

---

## Example Request

GET/news/french open

---

## Example Response

```json
[
  {
    "title": "French Open final: Alexander Zverev beats Flavio Cobolli in 5 sets for long-awaited first Grand Slam title",
    "summary": "Alexander Zverev beat Flavio Cobolli 6-1, 4-6, 6-4, 6 -4 in the French Open final. It is the first tournament of any sort he's won in more than a year. He is the seventh-oldest man in tennis history to win his first major."
  },
  {
    "title": "Remembering Alcaraz and Sinner's Epic 2025 French Open Final: A Historic Comeback",
    "summary": "Carlos Alcaraz and Jannik Sinner met in the men's final of the French Open in 2026. The match lasted for five hours and 29 minutes, requiring five sets and three tiebreakers to determine a champion. Sinner would go on to win the final at Wimbledon and the US Open."
  },
  {
    "title": "Brad Pitt, Ines de Ramon Have Most Public Date Yet at French Open 2026",
    "summary": "Ines de Ramon and Maria Sharapova attended the French Open final in Paris. The pair wore matching outfits and held hands as they watched the match. Ines wore a black dress and Maria wore a white dress with a black blouse."
  },
  {
    "title": "Russian teen Mirra Andreeva says she had to overcome so many demons inside to win the French Open",
    "summary": "Russia's Mirra Andreeva beat Poland's Maja Chwalinska 6-3, 6-2. She is the youngest woman to win the clay-court Grand Slam since Monica Seles was 18 in 1992. Alexander Zverev plays Flavio Cobolli in the men’s final on Sunday."
  }
]
```

Refer to the screenshots in the screenshots folder to see the interactive docs version

---

## Installation

```bash
git clone <repository-url >
cd Article-Summarizer

pip install -r requirements.txt
```

---

## Running the application

```bash
fastapi dev summarizer.py
```

Visit:

```text
http://localhost:8000/docs
```

---

## Future Improvements

- Multi-Article comparison
- Sentiment Analysis integration
- Support for Additional summarization models






