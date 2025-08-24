import csv

class ParkRecordsLoader:
    """A utility class to load park records from a CSV file."""

    def __init__(self, filepath):
        """
        Initializes the ParkRecordsLoader with the path to the CSV file.

        Args:
            filepath (str): The path to the park records CSV file.
        """
        self.filepath = filepath

    def load(self):
        """
        Loads the park records from the CSV file.

        Returns:
            list[dict]: A list of dictionaries, where each dictionary
                        represents a park record.
        """
        records = []
        with open(self.filepath, mode='r', encoding='utf-8') as infile:
            reader = csv.DictReader(infile)
            for row in reader:
                records.append(row)
        return records
