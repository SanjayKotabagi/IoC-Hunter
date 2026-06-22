from datetime import datetime
from app import db

class IoC(db.Model):
    __tablename__ = 'iocs'
    
    id = db.Column(db.Integer, primary_key=True)
    value = db.Column(db.String(255), unique=True, nullable=False, index=True)
    type = db.Column(db.String(50), nullable=False) # IP, Domain, Hash, URL
    source = db.Column(db.String(100), default='Manual')
    risk_score = db.Column(db.Integer, default=0)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationship to sweeps
    sweeps = db.relationship('SweepResult', backref='ioc', lazy=True, cascade='all, delete-orphan')

    def to_dict(self):
        return {
            'id': self.id,
            'value': self.value,
            'type': self.type,
            'source': self.source,
            'risk_score': self.risk_score,
            'created_at': self.created_at.isoformat()
        }
