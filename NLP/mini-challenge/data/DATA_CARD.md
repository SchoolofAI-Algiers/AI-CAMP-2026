# Data Card: Night Watch

This card describes the request-text dataset for the 7-label night watch challenge

## Task

Classify each http request into one of seven traffic categories. examples contain request text only, not the server's access-log record, response, or waf rule metadata

## Files

| file                      |   rows | columns                |
| ------------------------- | -----: | ---------------------- |
| `train.csv`             | 38,035 | `id, request, label` |
| `test.csv`              |  5,250 | `id, request`        |
| `sample_submission.csv` |  5,250 | `id, label`          |

`id` identifies a row and is not a model feature. `request` contains the http request line and may include headers or a body. `label` is present only in the training data

## Labels

| label              | meaning                                                |
| ------------------ | ------------------------------------------------------ |
| `benign`         | ordinary requests and non-attack traffic               |
| `sqli`           | sql injection                                          |
| `xss`            | cross-site scripting                                   |
| `path_traversal` | attempts to access files outside the intended web root |
| `cmd_injection`  | operating-system command injection                     |
| `log4shell`      | jndi lookup probes associated with log4shell           |
| `recon`          | endpoint and service discovery                         |

## Training Data

Training split combines 31,867 curated and augmented wamm requests, 2,668 single-category modsecurity events used as weak-label examples, and 3,500 synthetic requests. modsecurity rule tags are weak annotations, not verified ground truth

`benign` includes capped wamm-normal rows and synthetic examples. `log4shell` is synthetic-only because neither source corpus supplies that label. synthetic examples are also included in the other train and dev classes

| label              |             rows |
| ------------------ | ---------------: |
| `benign`         |            3,000 |
| `sqli`           |           13,700 |
| `xss`            |            1,111 |
| `path_traversal` |            8,500 |
| `cmd_injection`  |           10,700 |
| `log4shell`      |              500 |
| `recon`          |              524 |
| **total**    | **38,035** |

the classes are imbalanced. macro f1 gives each label equal weight when scoring

## Processing and Limitations

- common secrets, hostnames, ip addresses, and email addresses are redacted before release
- wamm is a curated and augmented research dataset
- the modsecurity source contains requests blocked by a web application firewall. only single-category rows were used for training, and their labels remain weak annotations
- the hidden test is entirely synthetic and uses organizer-only templates. scores measure performance on this constructed test set, not production detection performance
- train and hidden test come from different mixtures of source data, so random-split validation can be optimistic

## Sources and Licence

The wamm requests are from the wamm ds-augmented-v2 dataset. the weak-label examples are selected from geza lucz's anonymized modsecurity dataset. the synthetic examples were created for this challenge

The challenge dataset is shared under cc by 4.0 with required source attribution. see [`NOTICE.md`](../NOTICE.md) for source credits, dataset citations, and third-party wordlist terms
