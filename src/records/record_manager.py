import json
import importlib

from pathlib import Path

class RecordManager:
    def __init__(self):
        self.records = {}
        self.records_path = Path(__file__).parent/"traits"
        
    def load_records(self):
        for file in self.records_path.glob("*.json"):
            with file.open("r",encoding='utf-8') as f:
                record = json.load(f)
            
            record_id = record['id']
            
            if record_id in self.records:
                raise ValueError(f"Duplicate Record ID: {record_id}")
            
            self.records[record_id] = record
    
    