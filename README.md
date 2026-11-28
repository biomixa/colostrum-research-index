# Bovine Colostrum Research Index

A free, open index of **110 published human studies of bovine colostrum** — randomized controlled trials, other clinical trials, systematic reviews and meta-analyses — pulled from PubMed.

**Browse it:** https://biomixa.github.io/colostrum-research-index/

| File | What it is |
|---|---|
| `data/bovine-colostrum-studies.csv` | One row per PubMed record |
| `data/bovine-colostrum-studies.json` | Same data with dataset metadata |
| `index.html` | Searchable, sortable web table (GitHub Pages) |

## Columns

`pmid`, `year`, `first_author`, `journal`, `title`, `design` (Randomized controlled trial / Clinical trial / Systematic review / Meta-analysis), `n` (participants as stated in the abstract; empty if not clearly stated), `topic` (our label), `doi`, `pmcid`, `pubmed_url`.

## Method

Query run on 2026-11-28 through NCBI E-utilities:

```
("bovine colostrum"[tiab] OR "colostrum supplementation"[tiab] OR "hyperimmune bovine colostrum"[tiab])
AND (randomized controlled trial[pt] OR clinical trial[pt] OR meta-analysis[pt] OR systematic review[pt])
AND humans[mh]
```

123 records came back; records where colostrum was not the subject were removed by hand, leaving 110. The parser is in `src/parse_pubmed.py`.

Being listed does not mean a study found a benefit. Read the abstracts.

## License

Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit “BIOMIXA” with a link to https://biomixa.github.io/colostrum-research-index/.
Bibliographic data comes from PubMed (U.S. National Library of Medicine).

## About

Maintained by [BIOMIXA](https://biomixa.com/) — grass-fed bovine colostrum powder from Irvine, California. New to colostrum? Read [what bovine colostrum is](https://biomixa.com/blogs/news/what-is-bovine-colostrum).

*These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease. Not medical advice — talk to your doctor, especially if pregnant, nursing, or allergic to dairy.*
