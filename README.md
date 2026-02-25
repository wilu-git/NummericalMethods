# Numerical Methods Solver

A web-based application for solving root-finding problems using numerical methods.

## Features

- **Bisection Method**: Fast convergence for root finding
- **Regula Falsi (False Position) Method**: Improved convergence using proportional positioning
- **Interactive UI**: Modern, responsive web interface
- **Real-time Graphing**: Visualize function behavior and roots using Plotly
- **Detailed Results**: View iteration-by-iteration results in formatted tables
- **Custom Functions**: Support for complex mathematical expressions

## Project Structure

```
NumericalMethods/
├── app.py                          # Flask application (main entry point)
├── index.html                      # Main HTML interface
├── requirements.txt                # Python dependencies
├── Methods/                        # Original Python method implementations
│   ├── bisection.py
│   ├── regulaFalsi.py
│   └── testing.py
├── static/
│   ├── css/
│   │   └── styles.css              # Application styling
│   ├── js/
│   │   ├── main.js                 # Core JavaScript utilities
│   │   ├── bisection.js            # Bisection method frontend
│   │   └── regulaFalsi.js          # Regula Falsi method frontend
│   └── libs/
│       └── plotly.min.js           # Plotly library (for graphing)
├── services/                       # Business logic layer
│   ├── __init__.py
│   ├── bisection_service.py        # Bisection method service
│   └── regulaFalsi_service.py      # Regula Falsi method service
├── controllers/                    # API route handlers (optional)
│   └── __init__.py
└── repositories/                   # Data access layer (optional)
    └── __init__.py
```

## Supported Mathematical Expressions

The application supports the following mathematical operators and functions:

### Operators
- Addition: `+`
- Subtraction: `-`
- Multiplication: `*`
- Division: `/`
- Power: `^`

### Functions
- Square root: `sqrt(x)`
- Trigonometric: `sin(x)`, `cos(x)`, `tan(x)`
- Logarithms: `log(x)` (base 10), `ln(x)` (natural log)
- Exponential: `exp(x)`
- Absolute value: `abs(x)`
- Constants: `pi`, `e`

### Examples
- Linear: `x - 5`
- Quadratic: `x^2 - 4`
- Polynomial: `x^3 - x - 2`
- Trigonometric: `sin(x) - 0.5`
- Complex: `x^3 - 5*x + 1`

## Installation

### Prerequisites
- Python 3.7 or higher
- pip (Python package manager)

### Setup Steps

1. **Clone or Download** the project to your local machine

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**
   ```bash
   python app.py
   ```

4. **Open Browser**
   Navigate to `http://localhost:5000` in your web browser

## Usage

### Bisection Method
1. Select the "Bisection Method" tab
2. Enter a mathematical function (e.g., `x - 5`)
3. Set the left bound (a) and right bound (b)
   - The function must have **opposite signs** at these points
4. Set tolerance and maximum iterations
5. Click "Solve"
6. View results:
   - Root value and function value at root
   - Iteration table showing each calculation step
   - Graph visualization of the function and root location

### Regula Falsi Method
1. Select the "Regula Falsi Method" tab
2. Enter a mathematical function (e.g., `x^3 - x - 2`)
3. Set points a and b
   - The function must have **opposite signs** at these points
4. Set the number of iterations
5. Click "Solve"
6. View results with table and graph

## API Endpoints

### POST `/api/bisection`
Solves using the bisection method

**Request Body:**
```json
{
  "function": "x - 5",
  "leftBound": 0,
  "rightBound": 11,
  "tolerance": 0.01,
  "iterations": 10
}
```

**Response:**
```json
{
  "success": true,
  "method": "bisection",
  "results": [[0, 0, 11, 5.5, -5, 6, 0.5], ...],
  "timestamp": "2026-02-25T10:30:00.000000"
}
```

### POST `/api/regulaFalsi`
Solves using the regula falsi method

**Request Body:**
```json
{
  "function": "x^3 - x - 2",
  "a": 1,
  "b": 2,
  "iterations": 5
}
```

**Response:**
```json
{
  "success": true,
  "method": "regulaFalsi",
  "results": [[1, 1, 2, 1.4, -1, 4, -0.456], ...],
  "timestamp": "2026-02-25T10:30:00.000000"
}
```

## Architecture Overview

### Frontend (HTML/CSS/JavaScript)
- `index.html`: Main UI with forms and results display
- `styles.css`: Modern, responsive styling with animations
- `main.js`: Utility functions and tab navigation
- `bisection.js`: Bisection method form handling
- `regulaFalsi.js`: Regula Falsi form handling

### Backend (Python/Flask)
- `app.py`: Flask application and API routes
- `services/bisection_service.py`: Bisection method implementation
- `services/regulaFalsi_service.py`: Regula Falsi method implementation

### Data Flow
1. User enters parameters in HTML form
2. JavaScript sends HTTP POST request to Flask API
3. Service receives request and validates inputs
4. Method calculates solution
5. Results returned as JSON
6. JavaScript displays results and graphs

## Troubleshooting

### "Invalid expression" error
- Check your mathematical expression syntax
- Ensure variables are represented as `x`
- Verify all parentheses are matched

### "Function values must have opposite signs"
- The function must cross the x-axis between the bounds
- Try adjusting your interval bounds

### Port already in use
- Change the port in `app.py` (default is 5000)
- Or stop the application using that port

### Graph not displaying
- Ensure Plotly library is loaded correctly
- Check browser console for JavaScript errors
- Verify the function expression is valid

## Performance Notes

- Bisection method: O(log n) iterations for convergence
- Regula Falsi method: Typically faster than bisection
- Graph generation: Limited to 200 points for performance

## Future Enhancements

- Add more numerical methods (Newton-Raphson, Secant method, etc.)
- Support for multiple roots
- Export results to CSV/PDF
- Method comparison tool
- Convergence analysis

## License

This project is created for educational purposes.

## Support

For issues or questions, please refer to the code comments or check the browser console for error messages.
