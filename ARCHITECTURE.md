# Project Architecture Documentation

## Overview
This is a web-based numerical methods solver with a Python backend and modern web frontend.

## Directory Structure

```
NumericalMethods/
│
├── 📄 app.py                          ← Flask server (START HERE)
├── 📄 index.html                      ← Main web interface
├── 📄 requirements.txt                ← Python dependencies
├── 📄 README.md                       ← Full documentation
├── 📄 run.bat                         ← Quick start (Windows)
├── 📄 run.sh                          ← Quick start (Linux/Mac)
│
├── 📁 Methods/                        ← Original Python methods
│   ├── __init__.py
│   ├── bisection.py                   ← Original bisection implementation
│   ├── regulaFalsi.py                 ← Original regula falsi implementation
│   └── testing.py                     ← Testing utilities
│
├── 📁 static/                         ← Frontend assets
│   ├── 📁 css/
│   │   └── styles.css                 ← Application styling
│   ├── 📁 js/
│   │   ├── main.js                    ← Core utilities & tab navigation
│   │   ├── bisection.js               ← Bisection method UI/API
│   │   ├── regulaFalsi.js             ← Regula Falsi method UI/API
│   │   └── animations.js              ← Animation utilities
│   └── 📁 libs/
│       └── plotly.min.js              ← Plotting library
│
├── 📁 services/                       ← Business Logic Layer
│   ├── __init__.py
│   ├── bisection_service.py           ← Bisection solving logic
│   └── regulaFalsi_service.py         ← Regula Falsi solving logic
│
├── 📁 controllers/                    ← API Route Handlers (Optional)
│   └── __init__.py
│
└── 📁 repositories/                   ← Data Access Layer (Optional)
    └── __init__.py
```

## Data Flow

### User Interaction → Backend Process

```
┌─────────────────────────────────────────────────────────────────┐
│  1. USER ENTERS DATA                                             │
│     - Function expression (e.g., "x - 5")                        │
│     - Bounds/parameters                                          │
│     - Iteration limits                                           │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  2. JAVASCRIPT CAPTURES FORM                                    │
│     - Validates inputs                                           │
│     - Sends JSON POST to API                                    │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  3. FLASK API RECEIVES REQUEST                                  │
│     - /api/bisection or /api/regulaFalsi                         │
│     - Validates JSON data                                        │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  4. SERVICE LAYER                                                │
│     - create_function() parses expression                        │
│     - bisection() or regula_falsi() solves                       │
│     - Returns iteration-by-iteration results                    │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  5. FLASK RETURNS JSON RESPONSE                                 │
│     - Success status                                             │
│     - All iteration data                                         │
│     - Timestamp                                                  │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ↓
┌─────────────────────────────────────────────────────────────────┐
│  6. JAVASCRIPT RENDERS RESULTS                                  │
│     - Displays statistics boxes                                  │
│     - Populates results table                                    │
│     - Plots function graph with root                             │
│     - Scrolls to results                                         │
└─────────────────────────────────────────────────────────────────┘
```

## Component Details

### Frontend Components

#### `index.html`
- Main web interface
- Two main sections: Bisection & Regula Falsi methods
- Form inputs for parameters
- Results containers with tables and graphs
- Tab navigation system

#### `static/css/styles.css`
- Modern, responsive design
- Gradient backgrounds
- Animations for UI elements
- Mobile-friendly layout
- Dark theme with purple gradient

#### `static/js/main.js`
- **Tab Navigation**: Switch between methods
- **Expression Parser**: Converts user input to valid math expressions
- **Function Generator**: Creates callable functions from expressions
- **Graph Helper**: Generates x,y points for plotting
- **Error Handling**: Displays error messages

#### `static/js/bisection.js`
- Form submission handler
- API call to `/api/bisection`
- Results display logic
- Graph visualization using Plotly
- Table population with iteration data

#### `static/js/regulaFalsi.js`
- Form submission handler
- API call to `/api/regulaFalsi`
- Results display logic
- Graph visualization with boundary points
- Table population with iteration data

### Backend Components

#### `app.py` (Flask Application)
**Main Routes:**
- `GET /` - Serves index.html
- `POST /api/bisection` - Solves bisection method
- `POST /api/regulaFalsi` - Solves regula falsi method
- `GET /static/<path>` - Serves CSS/JS files

**Key Functions:**
- Route handlers with input validation
- Error handling and logging
- JSON request/response handling

#### `services/bisection_service.py`
**Functions:**
- `create_function(expr)` - Parses mathematical expression
- `bisection(function, bounds, tolerance, iterations)` - Core algorithm
- `solve_bisection(function_expr, ...)` - Main service function

**Supported Math:**
- Basic operators: +, -, *, /, ^
- Functions: sqrt, sin, cos, tan, log, ln, exp, abs
- Constants: pi, e

#### `services/regulaFalsi_service.py`
**Functions:**
- `create_function(expr)` - Parses mathematical expression
- `regula_falsi(function, a, b, iterations)` - Core algorithm
- `solve_regula_falsi(function_expr, ...)` - Main service function

**Same math support as bisection**

## Mathematical Methods

### Bisection Method
```
Algorithm:
1. Find midpoint c = (a + b) / 2
2. Evaluate f(a), f(b), f(c)
3. If f(c) * f(a) < 0: root in [a, c], set b = c
4. Else: root in [c, b], set a = c
5. Repeat until convergence or max iterations

Convergence: Linear (O(log n))
Advantage: Always converges if interval contains root
```

### Regula Falsi (False Position) Method
```
Algorithm:
1. Calculate: c = a - f(a) * (b - a) / (f(b) - f(a))
2. Evaluate f(c)
3. If f(c) * f(a) < 0: root in [a, c], set b = c
4. Else: root in [c, b], set a = c
5. Repeat until max iterations

Convergence: Better than bisection
Advantage: Uses slope information for faster root finding
```

## API Specifications

### POST /api/bisection

**Request:**
```json
{
  "function": "x - 5",
  "leftBound": 0,
  "rightBound": 11,
  "tolerance": 0.01,
  "iterations": 10
}
```

**Response (Success):**
```json
{
  "success": true,
  "method": "bisection",
  "results": [
    [0, 0, 11, 5.5, -5, 6, 0.5],
    [1, 0, 5.5, 2.75, -5, 0.5, -2.25],
    ...
  ],
  "timestamp": "2026-02-25T10:30:00.000000"
}
```

**Response (Error):**
```json
{
  "error": "Function values at boundaries must have opposite signs"
}
```

### POST /api/regulaFalsi

**Request:**
```json
{
  "function": "x^3 - x - 2",
  "a": 1,
  "b": 2,
  "iterations": 5
}
```

**Response (Success):**
```json
{
  "success": true,
  "method": "regulaFalsi",
  "results": [
    [1, 1, 2, 1.4, -1, 4, -0.456],
    ...
  ],
  "timestamp": "2026-02-25T10:30:00.000000"
}
```

## How to Extend

### Adding a New Method

1. **Create Service** (`services/new_method_service.py`)
   - Implement `create_function(expr)` function parser
   - Implement `new_method(function, parameters)` algorithm
   - Implement `solve_new_method(function_expr, ...)` service

2. **Add Route** (in `app.py`)
   ```python
   @app.route('/api/newMethod', methods=['POST'])
   def api_new_method():
       # ... validation and calling service
   ```

3. **Create Frontend**
   - Add new tab button in `index.html`
   - Create `static/js/newMethod.js` with form handler
   - Add form section in `index.html`

4. **Update CSS**
   - Add method-specific styling if needed

### Adding More Functions

Edit `create_function()` in service files:
```python
safe_dict = {
    'asin': math.asin,      # Add arcsine
    'acos': math.acos,      # Add arccosine
    # ... more functions
}
```

## Running the Application

### Windows
```bash
run.bat
```

### Linux/Mac
```bash
bash run.sh
```

### Manual
```bash
pip install -r requirements.txt
python app.py
```

Then open: `http://localhost:5000`

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Port 5000 in use | Change port in `app.py` line 132 |
| Invalid expression error | Check expression syntax, ensure `x` is variable |
| Sign change error | Ensure f(a) and f(b) have opposite signs |
| Module not found | Run `pip install -r requirements.txt` |
| Graph not showing | Check browser console, verify expression is valid |

## Performance Considerations

- **Bisection**: O(log n) iterations, reliable but slower
- **Regula Falsi**: Typically 2-3x faster than bisection
- **Function Parsing**: ~1ms per evaluation
- **Graph Generation**: Limited to 200 points for performance
- **Large Intervals**: Function graphing calculates 200 points over interval

## Security Notes

- Expression evaluation uses restricted namespace
- No arbitrary code execution possible
- Inputs validated on frontend and backend
- Error messages don't expose system details

## File Size Reference

```
index.html          ~8 KB
styles.css          ~10 KB
main.js             ~3 KB
bisection.js        ~4 KB
regulaFalsi.js      ~5 KB
app.py              ~4 KB
bisection_service   ~4 KB
regulaFalsi_service ~4 KB
```

Total project: ~50 KB (excluding libraries)
