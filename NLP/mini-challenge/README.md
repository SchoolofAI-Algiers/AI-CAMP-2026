# AI Camp: Night Watch

### Catch the intruders in the requests: an NLP challenge by School of AI Algiers

> It is 2 a.m., our website `ai-camp.example` is getting strange visitors. each example is an http request, with a method, path, headers, and sometimes a body. read it and name the intruder

**task** · multi-class classification of http requests
**classes** · `benign` · `sqli` · `xss` · `path_traversal` · `cmd_injection` · `log4shell` · `recon`
**metric** · macro-averaged f1, so each class counts equally
**format** · the participant data in this repo uses the same request-text format as the kaggle challenge

## This? nlp problem?

An http request is text with its own grammar. tokenization choices decide everything: word tokens can break on `%27`, `/**/` and `${jndi:...}`, while character n-grams can preserve those patterns. decoding first can help too. attackers obfuscate on purpose, so the hidden test uses held-out request templates

## Data

| file                           |   rows | columns                |
| ------------------------------ | -----: | ---------------------- |
| `data/train.csv`             | 38,035 | `id, request, label` |
| `data/test.csv`              |  5,250 | `id, request`        |
| `data/sample_submission.csv` |  5,250 | `id, label`          |

each `request` contains raw http request text, such as a request line, headers, and sometimes a body. common secrets, hostnames, and identifiers have been redacted

full details and source notes are in [`data/DATA_CARD.md`](data/DATA_CARD.md)

## Rules

1. train on `data/train.csv` and publicly available pretrained models or embeddings
2. submit one csv with columns `id,label` and labels exactly as above
3. teams can have 1 or 2 people, with up to 5 submissions per day on kaggle
4. the public leaderboard uses 30 % of test rows and the final ranking uses the other 70 %, revealed at the end

## Quick start

```bash
pip install -r requirements.txt
python baselines/baseline.py --data data
jupyter notebook notebooks/01_night_watch_starter.ipynb
```

or open the notebook on kaggle or colab and attach the competition data

## What to expect

The training data combines curated request examples, weakly labeled waf events, and synthetic requests. the hidden test uses held-out synthetic request templates, so a random row split is only a quick baseline and may not predict leaderboard performance

## Ideas to climb

split the request line, path, query, headers, and body / combine word and char features / normalize encodings carefully / mask host and ip values / use class weights / try a char-cnn / fine-tune a small pretrained transformer / build a shifted validation set

## Repository layout

```
data/          train.csv  test.csv  sample_submission.csv  DATA_CARD.md
src/seeds/     public payload wordlists
baselines/     baseline.py
notebooks/     01_night_watch_starter.ipynb
```

## Credits and Licence

code: MIT. challenge data: CC BY 4.0, with source attributions in [`NOTICE.md`](NOTICE.md). payload and path wordlists come from SecLists (MIT), see [`NOTICE.md`](NOTICE.md)

© school of ai algiers - ai camp
