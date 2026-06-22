from celery.schedules import crontab
from app import celery_app
from app.services.threat_feed import ThreatFeedService
from app.services.ioc_service import IoCService
from app.services.sweep_engine import SweepEngine

@celery_app.task
def fetch_and_process_threats():
    """
    Periodic task to fetch new IoCs from threat feeds.
    """
    print("Running scheduled threat feed fetch...")
    service = ThreatFeedService()
    iocs = service.fetch_latest_iocs()
    
    new_ioc_ids = []
    for item in iocs:
        ioc = IoCService.add_or_update_ioc(
            value=item['value'],
            ioc_type=item['type'],
            source=item['source'],
            risk_score=item['risk_score']
        )
        if ioc.risk_score >= 80:
            new_ioc_ids.append(ioc.id)
            
    # Automatically trigger sweeps for high risk IoCs
    for ioc_id in new_ioc_ids:
        run_ioc_sweep.delay(ioc_id)

@celery_app.task
def run_ioc_sweep(ioc_id: int):
    """
    Background task to run a sweep for a specific IoC.
    """
    print(f"Running automated sweep for IoC ID: {ioc_id}")
    SweepEngine.run_sweep(ioc_id)

# Setup Periodic Tasks
@celery_app.on_after_configure.connect
def setup_periodic_tasks(sender, **kwargs):
    # Fetch feeds every hour
    sender.add_periodic_task(
        crontab(minute=0, hour='*'),
        fetch_and_process_threats.s(),
    )
