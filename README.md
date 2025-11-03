## LLMs for Tabular Data Analysis (Credit Risk Classification)

This project explores whether Large Language Models (LLMs) can perform competitively on **tabular data classification**, specifically predicting **credit risk** (good vs bad borrowers). The study compares traditional machine learning models with a **finetuned Qwen 2.5 3B** model (using LoRA), along with prompt-only LLM methods.

### Project Overview
Most real-world enterprise data is **structured** (tables, spreadsheets, SQL). Since LLMs primarily operate on text, we evaluate methods to adapt tabular data for LLMs through **text and JSON serialization**, and then compare performance against classical ML models.

### Methods
- Simulated a credit risk dataset using controlled underlying patterns.
- Trained baseline ML models:
  - Dummy Classifier
  - K-Nearest Neighbors (KNN)
  - Support Vector Machine (SVM)
  - Decision Tree
- Serialized tabular rows into **text** and **JSON** formats to feed into the LLM.
- Finetuned **Qwen 2.5 3B** using **LoRA**.
- Investigated effects of:
  - Sample size variation
  - Number of features
  - Pattern/noise disturbances (label flipping, injected noise)
  - Missing data (random missing vs block missing)
  - Prompt-only methods (zero-shot, few-shot, chain-of-thought)

### Key Results (AUROC)
- Base dataset (~1000 samples, 13 features):
  - **SVM:** 98.93%
  - **Finetuned LLM:** 98.27%
- Small dataset (100 samples):
  - Traditional ML: 95.45%
  - Finetuned LLM: 79.8%
- Larger dataset (1500 samples):
  - Traditional ML: 99.17%
  - Finetuned LLM: 96.26%
- Missing data effects:
  - Random missing → LLM AUROC ≈ 68.36%
  - Block missing → LLM AUROC ≈ 93.73%

### Key Insights
- Traditional ML models are **still superior** on structured data.
- Finetuned LLMs can get **close**, but require more computational cost.
- LLM performance degrades heavily when **missingness is random**, but not when missing in **structured blocks**.
- **Prompt-only** methods significantly underperform compared to finetuning.

### Installation
Make sure you are using Python 3.8+.

```bash
pip install -r requirements.txt
```

### Resources
Run cells in the notebook sequentially. GPU recommended (A40 or better). 

### Team
- Akshat Dasula (GitHub: AkshatDasula/AkshatMittu)
- Anjali Vemula (GitHub: VemulaAnjali)
 
