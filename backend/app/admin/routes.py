from flask import request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from . import admin_bp
from ..models import db, User, Video, VideoStatus, Report, ReportStatus, ReportTargetType

@admin_bp.route('/reports', methods=['GET'])
@jwt_required()
def get_reports():
    try:
        # Check if user is admin
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or user.role.value not in ['admin', 'moderator']:
            return jsonify({'message': 'Access denied'}), 403
        
        # Get query parameters
        page = request.args.get('page', 1, type=int)
        per_page = min(request.args.get('per_page', 10, type=int), 100)
        status = request.args.get('status', 'pending')  # pending, resolved, dismissed
        
        # Build query
        query = Report.query
        
        # Filter by status
        if status in ['pending', 'resolved', 'dismissed']:
            query = query.filter_by(status=ReportStatus(status.upper()))
        
        # Order by creation date
        query = query.order_by(Report.created_at.desc())
        
        # Paginate
        reports = query.paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        # Format response
        report_list = []
        for report in reports.items:
            target_info = None
            if report.target_type == ReportTargetType.VIDEO:
                video = Video.query.get(report.target_id)
                if video:
                    target_info = {
                        'id': video.id,
                        'title': video.title,
                        'slug': video.slug
                    }
            elif report.target_type == ReportTargetType.USER:
                target_user = User.query.get(report.target_id)
                if target_user:
                    target_info = {
                        'id': target_user.id,
                        'username': target_user.username,
                        'email': target_user.email
                    }
            
            report_list.append({
                'id': report.id,
                'target_type': report.target_type.value,
                'target_id': report.target_id,
                'target_info': target_info,
                'reason': report.reason,
                'status': report.status.value,
                'created_at': report.created_at.isoformat(),
                'reporter': {
                    'id': report.reporter.id,
                    'username': report.reporter.username
                }
            })
        
        return jsonify({
            'reports': report_list,
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': reports.total,
                'pages': reports.pages
            }
        }), 200
        
    except Exception as e:
        return jsonify({'message': 'Failed to fetch reports', 'error': str(e)}), 500

@admin_bp.route('/reports/<int:report_id>/resolve', methods=['POST'])
@jwt_required()
def resolve_report(report_id):
    try:
        # Check if user is admin
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or user.role.value not in ['admin', 'moderator']:
            return jsonify({'message': 'Access denied'}), 403
        
        # Get report
        report = Report.query.get(report_id)
        if not report:
            return jsonify({'message': 'Report not found'}), 404
        
        # Update report status
        report.status = ReportStatus.RESOLVED
        report.resolved_at = db.func.now()
        
        # Take action based on target type
        data = request.get_json()
        action = data.get('action', 'none')  # remove, hide, ban, none
        
        if action == 'remove' and report.target_type == ReportTargetType.VIDEO:
            video = Video.query.get(report.target_id)
            if video:
                video.status = VideoStatus.REMOVED
        elif action == 'ban' and report.target_type == ReportTargetType.USER:
            target_user = User.query.get(report.target_id)
            if target_user:
                target_user.role = 'user'  # Remove admin/moderator privileges
        
        db.session.commit()
        
        return jsonify({
            'message': 'Report resolved successfully',
            'report': {
                'id': report.id,
                'status': report.status.value
            }
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to resolve report', 'error': str(e)}), 500

@admin_bp.route('/reports/<int:report_id>/dismiss', methods=['POST'])
@jwt_required()
def dismiss_report(report_id):
    try:
        # Check if user is admin
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)
        
        if not user or user.role.value not in ['admin', 'moderator']:
            return jsonify({'message': 'Access denied'}), 403
        
        # Get report
        report = Report.query.get(report_id)
        if not report:
            return jsonify({'message': 'Report not found'}), 404
        
        # Update report status
        report.status = ReportStatus.DISMISSED
        report.resolved_at = db.func.now()
        
        db.session.commit()
        
        return jsonify({
            'message': 'Report dismissed successfully',
            'report': {
                'id': report.id,
                'status': report.status.value
            }
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'message': 'Failed to dismiss report', 'error': str(e)}), 500