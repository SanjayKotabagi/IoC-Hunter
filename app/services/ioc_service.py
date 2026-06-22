from app import db
from app.models.ioc import IoC

class IoCService:
    @staticmethod
    def add_or_update_ioc(value: str, ioc_type: str, source: str, risk_score: int):
        """
        Adds a new IoC or updates the risk score of an existing one.
        """
        ioc = IoC.query.filter_by(value=value).first()
        if ioc:
            # Simple risk scoring logic: increase score if seen again
            ioc.risk_score = min(100, ioc.risk_score + (risk_score // 2))
            # Append source if not already there
            if source not in ioc.source:
                ioc.source += f", {source}"
        else:
            ioc = IoC(value=value, type=ioc_type, source=source, risk_score=risk_score)
            db.session.add(ioc)
        
        db.session.commit()
        return ioc

    @staticmethod
    def normalize_type(value: str) -> str:
        """
        A helper to guess the IoC type if not explicitly provided.
        """
        import re
        if re.match(r"^(?:[0-9]{1,3}\.){3}[0-9]{1,3}$", value):
            return "IP"
        elif len(value) in [32, 40, 64] and re.match(r"^[a-fA-F0-9]+$", value):
            return "Hash"
        elif "://" in value:
            return "URL"
        else:
            return "Domain"
