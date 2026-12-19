"""
We will use Object Oriented Programming for testing our algortihm.
"""
import joblib  # import the saved machine learning model.


class BookPredictor: # Class
    def __init__(self, model_path="models/book_classifier.joblib"): # Method to initialize
        self.model = joblib.load(model_path)

    def predict(self, title: str) -> str:
        """Return the predicted category for one book title.

        Raises ValueError if the title is empty, or if none of its words were seen in training
        (the model has nothing to go on then, so any answer would be a guess).
        """
        if not isinstance(title, str) or not title.strip():
            raise ValueError("Book title cannot be empty")
        if self.model.named_steps["tfidf"].transform([title]).nnz == 0:
            raise ValueError("None of the words in this title were seen in training")

        return self.model.predict([title])[0]
