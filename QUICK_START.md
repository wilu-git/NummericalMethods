# Quick Reference Guide

## Getting Started (30 seconds)

### Windows Users
1. Double-click `run.bat`
2. Open browser to `http://localhost:5000`
3. Start solving equations!

### Mac/Linux Users
1. Run `bash run.sh`
2. Open browser to `http://localhost:5000`
3. Start solving equations!

---

## Manual Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the server
python app.py

# 3. Open browser
http://localhost:5000
```

---

## Using the App

### Bisection Method
| Step | Action |
|------|--------|
| 1 | Click "Bisection Method" tab |
| 2 | Enter function (e.g., `x - 5`) |
| 3 | Set left bound (0) and right bound (11) |
| 4 | Set tolerance (0.01) and max iterations (10) |
| 5 | Click "Solve" |
| 6 | View results, table, and graph |

### Regula Falsi Method
| Step | Action |
|------|--------|
| 1 | Click "Regula Falsi Method" tab |
| 2 | Enter function (e.g., `x^3 - x - 2`) |
| 3 | Set point a (1) and point b (2) |
| 4 | Set iterations (5) |
| 5 | Click "Solve" |
| 6 | View results, table, and graph |

---

## Function Examples

### Easy (Linear)
- `x - 5` → Root: 5
- `2*x - 10` → Root: 5

### Medium (Polynomial)
- `x^2 - 4` → Roots: 2, -2
- `x^3 - 8` → Root: 2

### Hard (Mixed)
- `x^3 - 5*x + 1` → Multiple roots
- `sin(x) - 0.5` → Trigonometric root

### With Functions
- `sqrt(x) - 2` → Root: 4
- `exp(x) - 10` → Root: ~2.3
- `log(x) - 1` → Root: 10

---

## Important Rules

✅ **Must Have**
- Function crosses X-axis in interval
- `f(a)` and `f(b)` have different signs
- Valid mathematical expression

❌ **Won't Work**
- Function doesn't cross between bounds
- Both f(a) and f(b) are positive/negative
- Syntax errors in expression

---

## File Structure

```
app.py              ← Server
index.html          ← Web page
/static/
  /css/styles.css   ← Styling
  /js/
    main.js         ← Utilities
    bisection.js    ← Bisection form
    regulaFalsi.js  ← Regula Falsi form
/services/
  bisection_service.py
  regulaFalsi_service.py
```

---

## Troubleshooting

| Problem | Solution |
|---------|----------|
| Can't load page | Server not running, use `run.bat` or `python app.py` |
| "Invalid expression" | Check formula syntax, use `x` as variable |
| "Function values must have opposite signs" | Adjust interval bounds |
| Port 5000 error | Close other app using port 5000 |
| Python not found | Install Python 3.7+ from python.org |

---

## API Endpoints (Advanced)

### Test Bisection
```bash
curl -X POST http://localhost:5000/api/bisection \
  -H "Content-Type: application/json" \
  -d '{
    "function": "x - 5",
    "leftBound": 0,
    "rightBound": 11,
    "tolerance": 0.01,
    "iterations": 10
  }'
```

### Test Regula Falsi
```bash
curl -X POST http://localhost:5000/api/regulaFalsi \
  -H "Content-Type: application/json" \
  -d '{
    "function": "x^3 - x - 2",
    "a": 1,
    "b": 2,
    "iterations": 5
  }'
```

---

## Supported Math Functions

| Notation | Meaning | Example |
|----------|---------|---------|
| `x` | Variable | `x - 5` |
| `+` | Addition | `x + 2` |
| `-` | Subtraction | `x - 3` |
| `*` | Multiply | `2*x` |
| `/` | Divide | `x/2` |
| `^` | Power | `x^2` |
| `sqrt` | Square root | `sqrt(x)` |
| `sin` | Sine | `sin(x)` |
| `cos` | Cosine | `cos(x)` |
| `tan` | Tangent | `tan(x)` |
| `log` | Log base 10 | `log(x)` |
| `ln` | Natural log | `ln(x)` |
| `exp` | e^x | `exp(x)` |
| `abs` | Absolute | `abs(x)` |
| `pi` | π | `sin(pi*x)` |
| `e` | Euler's number | `e^x` |

---

## Output Explanation

### Statistics Box
- **Root**: The approximate value where f(x) ≈ 0
- **f(Root)**: The actual function value at the root
- **Iterations**: Number of calculation steps performed

### Results Table
- **Iteration**: Which calculation step (0-indexed)
- **a**: Left or lower bound
- **b**: Right or upper bound
- **c**: Calculated midpoint or false position
- **f(a), f(b), f(c)**: Function values at each point

### Graph
- **Blue line**: Your function f(x)
- **Red star**: The found root
- **Dashed line**: X-axis (y=0)
- **Green/Yellow dots**: Boundary points (Regula Falsi)

---

## Example Walkthrough

### Finding the root of f(x) = x - 5

**Step 1:** Open app, keep Bisection tab
**Step 2:** Enter function: `x - 5`
**Step 3:** Set bounds: a=0, b=11
**Step 4:** Set tolerance: 0.01, iterations: 10
**Step 5:** Click Solve

**Results:**
- Root ≈ 5.00
- f(5) ≈ 0.00
- Iterations: 4

---

## Next Steps

1. ✅ Start the server (`run.bat` or `python app.py`)
2. ✅ Open browser to localhost:5000
3. ✅ Try example functions
4. ✅ Compare bisection vs regula falsi speeds
5. ✅ Experiment with different intervals

---

## Need Help?

- Check README.md for detailed documentation
- See ARCHITECTURE.md for technical details
- Review comments in source code
- Check browser console (F12) for errors

---

**Ready? Start with `run.bat`! 🚀**
