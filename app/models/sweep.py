from datetime import datetime
from app import db

class SweepResult(db.Model):
    __tablename__ = 'sweep_results'
    
    id = db.Column(db.Integer, primary_key=True)
    ioc_id = db.Column(db.Integer, db.ForeignKey('iocs.id'), nullable=False)
    siem_type = db.Column(db.String(50), nullable=False) # e.g., Splunk
    query_executed = db.Column(db.Text, nullable=False)
    raw_results = db.Column(db.Text) # JSON string of results
    hit_count = db.Column(db.Integer, default=0)
    status = db.Column(db.String(50), default='Pending') # Pending, Completed, Failed
    error_message = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def to_dict(self):
        return {
            'id': self.id,
            'ioc_id': self.ioc_id,
            'ioc_value': self.ioc.value if self.ioc else None,
            'siem_type': self.siem_type,
            'query_executed': self.query_executed,
            'hit_count': self.hit_count,
            'status': self.status,
            'created_at': self.created_at.isoformat()
        }
