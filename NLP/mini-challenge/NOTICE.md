# third-party material

## wamm requests

the curated and augmented request examples are adapted from **wamm ds-augmented-v2** by heba osama, omar elebiary, youssef qassim, mohamed amgad, ahmed maghawry, ahmed saafan, and haitham ghalwash

source: https://github.com/CyShield-Security-R-D/WAMM-Dataset-Repository  
paper: heba osama et al, "enhanced web payload classification using wamm: an ai-based framework for dataset refinement and model evaluation", ieee access, vol 14, pp 61512-61527, 2026  
doi: https://doi.org/10.1109/ACCESS.2026.3685450  
licence: [cc by 4.0](https://creativecommons.org/licenses/by/4.0/)

the source dataset is derived from the sr-bh 2020 dataset and includes substantial relabeling, filtering, and augmentation by the wamm authors. this challenge further maps labels, redacts common identifiers, and selects examples

the wamm authors cite the original sr-bh dataset as: t s riera et al, "a new multi-label dataset for web attacks capec classification using machine learning techniques", computers & security, vol 120, 2022, article 102788

## modsecurity requests

the weak-label examples are selected from geza lucz, **a thirty-day dataset of malicious http requests blocked by owasp modsecurity on a production web server**

source: https://doi.org/10.5281/zenodo.17178461  
licence: [cc by 4.0](https://creativecommons.org/licenses/by/4.0/)

only single-category mapped rows were included in training. modsecurity annotations are weak labels, not verified ground truth

## synthetic data

synthetic training, development, and test requests were created for the night watch challenge. challenge-generated data is released under [cc by 4.0](https://creativecommons.org/licenses/by/4.0/)

## seclists wordlists

`src/seeds/` contains public wordlists copied from **SecLists** by Daniel Miessler and contributors, released under the MIT licence  
source: https://github.com/danielmiessler/SecLists

files: `Fuzzing/Databases/SQLi/Generic-SQLi.txt`, `Generic-BlindSQLi.fuzzdb.txt`, `Fuzzing/XSS/robot-friendly/XSS-Jhaddix.txt`, `Fuzzing/XSS/human-friendly/XSS-Cheat-Sheet-PortSwigger.txt`, `Fuzzing/LFI/LFI-Jhaddix.txt`, `Discovery/Web-Content/common.txt`, and `Discovery/Web-Content/CMS/wordpress.fuzz.txt`

some entries originate from FuzzDB and other community lists referenced by SecLists. retain the original licence text when redistributing those files
