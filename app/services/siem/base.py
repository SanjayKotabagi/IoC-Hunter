from abc import ABC, abstractmethod

class BaseSIEMConnector(ABC):
    @abstractmethod
    def connect(self):
        """Establish connection to the SIEM."""
        pass

    @abstractmethod
    def execute_query(self, query: str) -> dict:
        """Execute a query and return results."""
        pass
