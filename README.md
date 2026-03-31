# SMILES to IUPAC Translation using Transformers

This project implements a transformer-based deep learning model for translating between SMILES representations and IUPAC chemical nomenclature.

## Features
- Bidirectional translation (SMILES ↔ IUPAC)
- Transformer-based sequence modeling
- RDKit-based chemical validation
- Integration-ready for DeepChem

## Dataset
PubChem + curated molecular datasets

## Evaluation Metrics
- BLEU Score
- Exact Match Accuracy
- Chemical Validity

## Setup
pip install -r requirements.txt

## Run Training
python src/train.py

## Future Work
- DeepChem integration
- Improved validation pipelines
- Model optimization

## Author
Aditya Agrawal