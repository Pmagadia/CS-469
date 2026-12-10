from sklearn.neighbors import KNeighborsClassifier
from sklearn import datasets
import pandas as pd
import csv


class knnWrapperClass:
    """Wraps sklearn's k-nearest neighbors so it can load CSV files,
    train, and predict without the main file dealing with any of it.
    """

    def __init__(self):
        """Set up empty spots for the model and the four data sets.

        The starter had these without self., which made them local
        variables that disappeared right after __init__ ran. Adding self.
        makes them belong to the object so the other methods can use them.
        """
        self.knn = None
        self.df_train = None
        self.df_train_target = None
        self.df_test = None
        self.df_test_target = None

    def train(self, neighbors):
        """Make the KNN classifier and train it on the training data.

        For KNN, training is really just remembering the training rows,
        so all the work happens later when predict looks for neighbors.

        Parameters
        ----------
        neighbors : int
            how many of the closest training rows get a vote
        """
        self.knn = KNeighborsClassifier(n_neighbors=neighbors)
        self.knn.fit(self.df_train, self.df_train_target)

    def predict(self):
        """Classify every row in the test data.

        Returns
        -------
        numpy array
            the predicted class for each test row, in the same order
        """
        return self.knn.predict(self.df_test)

    def import_train_file(self, trainDataFile, trainTargetFile):
        """Load the training data and its labels from CSV files.

        Parameters
        ----------
        trainDataFile : str
            CSV with one training row per line
        trainTargetFile : str
            CSV with the class for each of those rows, same order
        """
        self.df_train = pd.read_csv(trainDataFile)
        # Only one column in the target file, so I just turn it into a list
        self.df_train_target = pd.read_csv(trainTargetFile)["classes"].to_list()

    def import_test_file(self, testDataFile, testTargetFile):
        """Load the test data and its real labels from CSV files.

        Parameters
        ----------
        testDataFile : str
            CSV with the rows to classify
        testTargetFile : str
            CSV with the real class for each test row, to check against
        """
        self.df_test = pd.read_csv(testDataFile)
        self.df_test_target = pd.read_csv(testTargetFile)["classes"].to_list()