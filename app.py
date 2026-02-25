"""
Flask Backend for Numerical Methods Solver
Serves the HTML interface and provides API endpoints for numerical methods
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
import os
import sys
from datetime import datetime

# Add Methods folder to path to import the methods
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'Methods'))

# Import services
from services.bisection_service import solve_bisection
from services.regulaFalsi_service import solve_regula_falsi

app = Flask(__name__, static_folder='static', template_folder='.')

# Configure logging
import logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# ============= ROUTES =============

@app.route('/')
def index():
    """Serve the main HTML page"""
    return send_from_directory('.', 'index.html')

# ============= API ENDPOINTS =============

@app.route('/api/bisection', methods=['POST'])
def api_bisection():
    """
    API endpoint for Bisection Method
    Expected JSON:
    {
        "function": "x - 5",
        "leftBound": 0,
        "rightBound": 11,
        "tolerance": 0.01,
        "iterations": 10
    }
    """
    try:
        data = request.json
        
        # Validate input
        if not data or 'function' not in data:
            return jsonify({'error': 'Missing function parameter'}), 400
        
        function_expr = data.get('function')
        left_bound = data.get('leftBound', 0)
        right_bound = data.get('rightBound', 10)
        tolerance = data.get('tolerance', 0.01)
        iterations = data.get('iterations', 10)

        # Validate numeric inputs
        try:
            left_bound = float(left_bound)
            right_bound = float(right_bound)
            tolerance = float(tolerance)
            iterations = int(iterations)
        except ValueError:
            return jsonify({'error': 'Invalid numeric input'}), 400

        # Solve using service
        results = solve_bisection(
            function_expr=function_expr,
            left_bound=left_bound,
            right_bound=right_bound,
            tolerance=tolerance,
            iterations=iterations
        )

        return jsonify({
            'success': True,
            'method': 'bisection',
            'results': results,
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        logger.error(f'Bisection error: {str(e)}')
        return jsonify({'error': str(e)}), 400


@app.route('/api/regulaFalsi', methods=['POST'])
def api_regula_falsi():
    """
    API endpoint for Regula Falsi Method
    Expected JSON:
    {
        "function": "x^3 - x - 2",
        "a": 1,
        "b": 2,
        "iterations": 5
    }
    """
    try:
        data = request.json
        
        # Validate input
        if not data or 'function' not in data:
            return jsonify({'error': 'Missing function parameter'}), 400
        
        function_expr = data.get('function')
        a = data.get('a', 1)
        b = data.get('b', 2)
        iterations = data.get('iterations', 5)

        # Validate numeric inputs
        try:
            a = float(a)
            b = float(b)
            iterations = int(iterations)
        except ValueError:
            return jsonify({'error': 'Invalid numeric input'}), 400

        # Solve using service
        results = solve_regula_falsi(
            function_expr=function_expr,
            a=a,
            b=b,
            iterations=iterations
        )

        return jsonify({
            'success': True,
            'method': 'regulaFalsi',
            'results': results,
            'timestamp': datetime.now().isoformat()
        })

    except Exception as e:
        logger.error(f'Regula Falsi error: {str(e)}')
        return jsonify({'error': str(e)}), 400


# ============= STATIC FILE ROUTES =============

@app.route('/static/<path:filename>')
def static_files(filename):
    """Serve static files"""
    return send_from_directory('static', filename)


# ============= ERROR HANDLERS =============

@app.errorhandler(404)
def not_found(error):
    """Handle 404 errors"""
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    logger.error(f'Internal server error: {str(error)}')
    return jsonify({'error': 'Internal server error'}), 500


if __name__ == '__main__':
    # Run the Flask app
    print("Starting Numerical Methods Solver...")
    print("Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000, host='127.0.0.1')
