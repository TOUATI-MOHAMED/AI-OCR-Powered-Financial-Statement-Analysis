# Balance Sheet Intelligence

PDF table extraction and basic financial consistency checking.

## Workflow
1. Render PDF pages.
2. Detect tables and recover rows/columns/cells with Table Transformer.
3. Run OCR and align detected text to cells.
4. Export CSV, JSON and XLSX.
5. Check `Total Assets = Total Liabilities + Total Equity` when mapped totals exist.

## Public resources
- FinTabNet.c: https://huggingface.co/datasets/bsmock/FinTabNet.c
- Table Transformer / PubTables-1M: https://github.com/microsoft/table-transformer
- Dataset paper: https://arxiv.org/abs/2303.00716

## Run
Open `notebooks/01_balance_sheet_extraction.ipynb` in Colab/Jupyter. The default demonstration is synthetic. Enable model inference only when ready to download model weights and process an authorized PDF.

## Evaluation
For a labelled corpus, report table detection AP/IoU and recall, OCR CER/WER, table structure metrics (GriTS/TEDS), line-item mapping accuracy and reconciliation error. Split by document/company to reduce leakage.

## Limitations
Merged cells, multi-row headers, page breaks, footnotes, rotation and low-quality scans are challenging. Reconciliation is a quality check, not an audit opinion.
