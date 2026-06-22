from flask import Blueprint, jsonify, request
from app.models.ioc import IoC
from app.models.sweep import SweepResult
from app.services.ioc_service import IoCService
from app.tasks.schedules import run_ioc_sweep

api_bp = Blueprint('api', __name__)

@api_bp.route('/iocs', methods=['GET'])
def get_iocs():
    iocs = IoC.query.order_by(IoC.created_at.desc()).limit(100).all()
    return jsonify([ioc.to_dict() for ioc in iocs])

@api_bp.route('/sweeps', methods=['GET'])
def get_sweeps():
    sweeps = SweepResult.query.order_by(SweepResult.created_at.desc()).limit(50).all()
    return jsonify([sweep.to_dict() for sweep in sweeps])

@api_bp.route('/sweep', methods=['POST'])
def manual_sweep():
    data = request.json
    value = data.get('value')
    if not value:
        return jsonify({"error": "IoC value is required"}), 400
        
    ioc_type = data.get('type') or IoCService.normalize_type(value)
    
    # Add to DB
    ioc = IoCService.add_or_update_ioc(value=value, ioc_type=ioc_type, source='Manual UI', risk_score=50)
    
    # Trigger background task
    run_ioc_sweep.delay(ioc.id)
    
    return jsonify({"message": "Sweep initiated", "ioc_id": ioc.id}), 202

@api_bp.route('/dashboard-stats', methods=['GET'])
def dashboard_stats():
    total_iocs = IoC.query.count()
    active_sweeps = SweepResult.query.filter_by(status='In Progress').count()
    completed_sweeps = SweepResult.query.filter_by(status='Completed').count()
    
    recent_threats = IoC.query.filter(IoC.risk_score >= 80).order_by(IoC.created_at.desc()).limit(5).all()
    
    return jsonify({
        "total_iocs": total_iocs,
        "active_sweeps": active_sweeps,
        "completed_sweeps": completed_sweeps,
        "recent_threats": [t.to_dict() for t in recent_threats]
    })
