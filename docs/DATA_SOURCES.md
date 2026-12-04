# Data Sources and Provenance

## Credit-score classification
**Source:** Paris Rohan, Kaggle, *Credit Score Classification*  
https://www.kaggle.com/datasets/parisrohan/credit-score-classification

The supplied notebook has the characteristic 100,000-row, 28-column schema and target `Credit_Score` with `Poor`, `Standard`, and `Good`. Download the CSVs from Kaggle; they are not redistributed in this repository.

Public reproductions of this benchmark describe it as synthetic/simulated. Verify the current Kaggle data card, provenance, terms and version before use. Do not represent it as verified credit-bureau histories or observed default outcomes.

## Financial table structure: FinTabNet.c
https://huggingface.co/datasets/bsmock/FinTabNet.c

Dataset paper: Smock, Pesala and Abraham, *Aligning Benchmark Datasets for Table Structure Recognition*, ICDAR 2023: https://arxiv.org/abs/2303.00716

FinTabNet.c is a corrected/canonicalized financial table-structure dataset. It is relevant to financial-table structure, but is not exclusively a balance-sheet line-item semantic dataset. Read the current dataset card and licence before use or redistribution.

## General table structure: PubTables-1M
Official code and dataset access: https://github.com/microsoft/table-transformer  
Paper: Smock, Pesala and Abraham, CVPR 2022: https://openaccess.thecvf.com/content/CVPR2022/html/Smock_PubTables-1M_Towards_Comprehensive_Table_Extraction_From_Unstructured_Documents_CVPR_2022_paper.html

PubTables-1M is a broad table-structure benchmark, primarily scientific-document oriented. Prefer FinTabNet for financial-domain relevance.

## Legacy balance-sheet example
Legacy notebook: https://github.com/TOUATI-MOHAMED/balance-sheet-extraction

The legacy notebook references local `balance-sheet.jpg` and a commented `test.pdf`, but does not identify their original source or licence. This portfolio does not attribute them to public benchmarks.

## Redistribution
Raw PDFs, annual reports, Kaggle CSV files, HF dataset archives and model weights are not bundled. Each provider's current terms remain applicable. The MIT licence covers only original code authored for this repository.
