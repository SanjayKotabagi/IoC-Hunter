from app import db
from app.models.ioc import IoC
from app.models.sweep import SweepResult
from app.services.ai_query_builder import AIQueryBuilder
from app.services.siem.splunk import SplunkConnector

class SweepEngine:
    @staticmethod
    def run_sweep(ioc_id: int):
        """
        Orchestrates the entire sweep process for a given IoC.
        """
        ioc = db.session.get(IoC, ioc_id)
        if not ioc:
            raise ValueError(f"IoC {ioc_id} not found.")

        # 1. Generate Query
        ai_builder = AIQueryBuilder()
        query = ai_builder.generate_siem_query(ioc.value, ioc.type, 'splunk')

        # 2. Record Pending Sweep
        sweep = SweepResult(
            ioc_id=ioc.id,
            siem_type='Splunk',
            query_executed=query,
            status='In Progress'
        )
        db.session.add(sweep)
        db.session.commit()

        # 3. Execute Query
        siem = SplunkConnector()
        try:
            siem.connect()
            result = siem.execute_query(query)
            
            sweep.status = 'Completed' if result.get('success') else 'Failed'
            sweep.hit_count = result.get('hit_count', 0)
            sweep.raw_results = result.get('raw_results', '')
            
        except Exception as e:
            sweep.status = 'Failed'
            sweep.error_message = str(e)
        finally:
            db.session.commit()
            
        return sweep
