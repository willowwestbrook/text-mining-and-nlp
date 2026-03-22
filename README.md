# Text Mining and NLP

Graduate-level natural language processing portfolio covering the full NLP pipeline — sentiment analysis, text classification, topic modeling, named entity recognition, and a final retrieval-augmented generation (RAG) system for document question answering.

---

## Skills Demonstrated

- **Sentiment Analysis** — Opinion mining and polarity classification using NLTK and scikit-learn
- **Text Classification** — Supervised categorization with machine learning models and vectorization pipelines
- **Topic Modeling** — Latent Dirichlet Allocation (LDA) for unsupervised topic discovery across document corpora
- **Named Entity Recognition** — spaCy NER applied to a custom recipe corpus with entity extraction, classification, and evaluation
- **RAG Pipeline Design** — End-to-end retrieval-augmented generation system for PDF document question answering
- **NLP Preprocessing** — Tokenization, stemming, stop word removal, TF-IDF and embedding-based vectorization

---

## Repository Contents

| File | Description |
|------|-------------|
| `sentiment_analysis/sentiment_analysis.ipynb` | Sentiment classification pipeline — polarity scoring and opinion mining |
| `sentiment_analysis/sentiment_analysis_presentation.pptx` | Sentiment analysis results presentation |
| `sentiment_analysis/sentiment_analysis_reflection.docx` | Written reflection on methodology and findings |
| `text_classification/text_classification.py` | Supervised text classification — feature extraction and model training |
| `text_classification/text_classification_presentation.pptx` | Text classification results presentation |
| `text_classification/text_classification_reflection.pptx` | Reflection on classification approach and outcomes |
| `topic_modeling/topic_modeling.ipynb` | LDA topic modeling — corpus preparation, model tuning, and topic interpretation |
| `topic_modeling/topic_modeling_presentation.pptx` | Topic modeling results presentation |
| `topic_modeling/topic_modeling_reflection.pdf` | Written reflection on topic coherence and model choices |
| `named_entity_recognition/named_entity_recognition.ipynb` | NER pipeline — spaCy entity extraction on a recipe corpus with evaluation |
| `named_entity_recognition/recipe_data_collection.py` | Script for collecting and preparing the recipe corpus |
| `named_entity_recognition/apple_pie_recipes_raw.txt` | Raw recipe corpus (250 apple pie recipes) |
| `named_entity_recognition/extra_recipes.txt` | Additional recipes used to extend the corpus |
| `named_entity_recognition/supplemental_recipes.txt` | Supplemental recipe data |
| `named_entity_recognition/apple_pie_recipes.csv` | Structured recipe dataset |
| `named_entity_recognition/apple_pie_ner_output.csv` | NER extraction output |
| `named_entity_recognition/apple_pie_recipes_ner_full_250.jsonl` | Full NER results in JSONL format |
| `named_entity_recognition/suspect_CARDINAL.csv` | Flagged CARDINAL entity extractions for review |
| `named_entity_recognition/suspect_PERSON.csv` | Flagged PERSON entity extractions for review |
| `named_entity_recognition/classification_report.png` | NER model classification report |
| `named_entity_recognition/confusion_matrix.png` | Confusion matrix visualization |
| `named_entity_recognition/test_accuracy.png` | Test accuracy output |
| `named_entity_recognition/training_accuracy_report.png` | Training accuracy visualization |
| `rag_pipeline/rag_pipeline.ipynb` | RAG system notebook — document ingestion, retrieval, and generation |
| `rag_pipeline/rag_pipeline.py` | RAG pipeline Python script |
| `rag_pipeline/rag_pipeline_report.docx` | Written report on RAG system design and evaluation |
| `rag_pipeline/rag_pipeline_project_brief.pdf` | Project brief and requirements |
| `rag_pipeline/text_mining_reference.pdf` | Reference article used as source document for the RAG pipeline |
| `rag_pipeline/captions_summary.csv` | Caption data extracted during RAG pipeline development |
| `rag_pipeline/rag_pipeline_presentation.mp4` | Final project presentation video |

---

## Repository Structure

```text
text-mining-and-nlp/
├── README.md
├── sentiment_analysis/
│   ├── sentiment_analysis.ipynb
│   ├── sentiment_analysis_presentation.pptx
│   └── sentiment_analysis_reflection.docx
├── text_classification/
│   ├── text_classification.py
│   ├── text_classification_presentation.pptx
│   └── text_classification_reflection.pptx
├── topic_modeling/
│   ├── topic_modeling.ipynb
│   ├── topic_modeling_presentation.pptx
│   └── topic_modeling_reflection.pdf
├── named_entity_recognition/
│   ├── named_entity_recognition.ipynb
│   ├── recipe_data_collection.py
│   ├── apple_pie_recipes_raw.txt
│   ├── extra_recipes.txt
│   ├── supplemental_recipes.txt
│   ├── apple_pie_recipes.csv
│   ├── apple_pie_ner_output.csv
│   ├── apple_pie_recipes_ner_full_250.jsonl
│   ├── suspect_CARDINAL.csv
│   ├── suspect_PERSON.csv
│   ├── classification_report.png
│   ├── confusion_matrix.png
│   ├── test_accuracy.png
│   └── training_accuracy_report.png
└── rag_pipeline/
    ├── rag_pipeline.ipynb
    ├── rag_pipeline.py
    ├── rag_pipeline_report.docx
    ├── rag_pipeline_project_brief.pdf
    ├── text_mining_reference.pdf
    ├── captions_summary.csv
    └── rag_pipeline_presentation.mp4
```

---

## Tools & Technologies

`Python` `NLTK` `spaCy` `scikit-learn` `Hugging Face Transformers` `LDA` `TF-IDF` `RAG` `Jupyter Notebook` `NLP`

---

## About This Repository

This repository is part of a broader data and analytics portfolio. The work here reflects graduate-level NLP skills directly relevant to roles in:

- Data Science
- Machine Learning Engineering
- Data Analysis
- Business Intelligence Engineering
- AI/NLP Engineering
