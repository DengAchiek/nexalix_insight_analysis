import pandas as pd

class UploadAgent:

    def load_file(self, filepath):

        if filepath.endswith(".csv"):
            return pd.read_csv(filepath)

        elif filepath.endswith(".xlsx"):
            return pd.read_excel(filepath)

        else:
            raise ValueError("Unsupported file format")