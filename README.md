# Social media account classification

[Training notebook](analysis.ipynb) · [Training table](user_fake_authentic_2class.csv) · [Flask prototype](app.py)

How well can profile features distinguish the two account labels in a sample? The notebook explores the data and evaluates classifiers including a decision tree, random forest and XGBoost. A prediction alone cannot establish who runs an account.

## Explore the models

From a fresh Python environment at the project root, run

```bash
python -m pip install jupyterlab pandas numpy matplotlib seaborn scikit-learn xgboost
jupyter lab analysis.ipynb
```

Inspect the class distribution before comparing scores. In each confusion matrix, check how often genuine profiles receive the other label. Treat those errors as a central limitation of the experiment.

## Application status

The Flask entry point imports modules under `utils`, including a database helper missing from this checkout. The [preprocessor](preprocess.py), [model loader](model_loader.py) and [interface](index.html) are at the repository root. The app needs those paths and the database integration reconciled before it can run from a fresh clone.

## Acknowledgments

Final year project developed at Parvatibai Genba Moze College of Engineering, Pune, under the guidance of **Prof. Indu Jadhav**, in collaboration with Chaudhari Durgesh Rajesh, Gadewar Vedant Prasad, and Kispotta Aman Victor. The underlying research was published in IRJMETS.

## License

This project is for academic and educational purposes.
