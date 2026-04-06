import os
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score, precision_score, recall_score, f1_score
from src.logger import get_logger
from src.custom_exception import CustomException

logger = get_logger(__name__) # Initialize logger for the ModelTraining class

class ModelTraining:
    def __init__(self, processed_data_path, model_output_path): # Initialize the ModelTraining class with input and output paths
        self.processed_path = processed_data_path             # Path to the processed data CSV file
        self.model_path = model_output_path           # Path to save the trained model artifact
        self.clf = None

        self.X_train, self.X_test, self.y_train, self.y_test = None, None, None, None 

        os.makedirs(self.model_path, exist_ok=True)  # Ensure model output directory exists
        logger.info(f"ModelTraining initialized with processed data: {self.processed_path} and model output: {self.model_path}") # Log initialization
        

    def load_data(self): # Load processed data from CSV file
        try:
            self.X_train = joblib.load(os.path.join(self.processed_path, 'X_train.pkl')) # Load training features
            self.X_test = joblib.load(os.path.join(self.processed_path, 'X_test.pkl'))   # Load testing features
            self.y_train = joblib.load(os.path.join(self.processed_path, 'y_train.pkl'))   # Load training labels
            self.y_test = joblib.load(os.path.join(self.processed_path, 'y_test.pkl'))   # Load testing labels
            logger.info(f"Processed data loaded successfully from {self.processed_path}")
            

        except Exception as e:
            logger.error(f"Error while loading data: {e}") # Log error and raise custom exception
            raise CustomException("Failed to load data", e) # Raise custom exception for better error handling
        
    def train_model(self): # Train a logistic regression model
        try:
            self.clf = LogisticRegression(random_state=42, max_iter=1000) # Initialize logistic regression model
            self.clf.fit(self.X_train, self.y_train) # Fit the model to the training data
            joblib.dump(self.clf, os.path.join(self.model_path, 'model.pkl')) # Save the trained model artifact
            logger.info("Model training completed successfully")
            
        except Exception as e:
            logger.error(f"Error while training model: {e}") # Log error and raise custom exception
            raise CustomException("Failed to train model", e) # Raise custom exception for better error handling
        
    def evaluate_model(self): # Evaluate the trained model on the test set
        try:
            y_pred = self.clf.predict(self.X_test) # Predict labels for the test set
            accuracy = accuracy_score(self.y_test, y_pred) # Calculate accuracy
            precision = precision_score(self.y_test, y_pred, average='weighted') # Calculate precision, using weighted average for multi-class classification
            recall = recall_score(self.y_test, y_pred, average='weighted') # Calculate recall, using weighted average for multi-class classification
            f1 = f1_score(self.y_test, y_pred, average='weighted') # Calculate F1 score, using weighted average for multi-class classification

            logger.info(f"Model Evaluation Done - Accuracy: {accuracy}, Precision: {precision}, Recall: {recall}, F1 Score: {f1}")
            
        except Exception as e:
            logger.error(f"Error while evaluating model: {e}") # Log error and raise custom exception
            raise CustomException("Failed to evaluate model", e) # Raise custom exception for better error handling
        

    def run(self): # Run the entire model training pipeline
        self.load_data() # Load the processed data
        self.train_model() # Train the model
        self.evaluate_model() # Evaluate the model on the test set


if __name__ == "__main__":
    trainer = ModelTraining(processed_data_path='artifacts/processed', model_output_path='artifacts/models') # Initialize the ModelTraining class with paths to processed data and model output
    trainer.run() # Run the model training pipeline