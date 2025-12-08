import pandas as pd
import chromadb
import uuid

from rich import _console

class Portfolio:
    def __init__(self, file_path= "email_generation_tool/app/resources/ai_tech_resources.csv"):
      self.file_path = file_path
      self.data = pd.read_csv(self.file_path)
      self.chroma_client = chromadb.PersistentClient('vectorstore')
      self.collection = self.chroma_client.get_or_create_collection(name="ai_tech_portfolio")
      
    def load_portfolio(self):
        if not self.collection.count():
            for _, row in self.data.iterrows():
                self.collection.add(documents = row["Technology"],
                                    metadatas= {"links": row["Source Material"]},
                                    ids = [str(uuid.uuid4())])
                
    def query_links(self, skills):
        
        return self.collection.query(query_texts= skills, n_results=2).get('metadatas', [])
                