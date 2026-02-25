// regulaFalsi.js - Handle Regula Falsi Method

document.addEventListener('DOMContentLoaded', function() {
    const regulaFalsiForm = document.getElementById('regulaFalsiForm');
    regulaFalsiForm.addEventListener('submit', handleRegulaFalsiSubmit);
});

async function handleRegulaFalsiSubmit(e) {
    e.preventDefault();

    // Get form values
    const functionExpr = document.getElementById('regulaFalsi-function').value;
    const a = parseFloat(document.getElementById('regulaFalsi-a').value);
    const b = parseFloat(document.getElementById('regulaFalsi-b').value);
    const iterations = parseInt(document.getElementById('regulaFalsi-iterations').value);

    // Validation
    if (!functionExpr.trim()) {
        utils.showError('regulaFalsi-results', 'Please enter a function');
        return;
    }

    if (a >= b) {
        utils.showError('regulaFalsi-results', 'Point a must be less than point b');
        return;
    }

    if (iterations < 1) {
        utils.showError('regulaFalsi-results', 'Iterations must be at least 1');
        return;
    }

    // Clear previous errors
    const form = document.getElementById('regulaFalsiForm');
    utils.clearErrors(form.parentElement);

    try {
        // Call API endpoint
        const response = await fetch('/api/regulaFalsi', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                function: functionExpr,
                a: a,
                b: b,
                iterations: iterations
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to solve equation');
        }

        const data = await response.json();
        displayRegulaFalsiResults(data, functionExpr, a, b);

    } catch (error) {
        console.error('Error:', error);
        utils.showError('regulaFalsi', error.message);
    }
}

function displayRegulaFalsiResults(data, functionExpr, a, b) {
    const resultsContainer = document.getElementById('regulaFalsi-results');
    const tableBody = document.getElementById('regulaFalsi-table-body');

    // Clear previous results
    tableBody.innerHTML = '';

    // Update statistics
    const root = data.results[data.results.length - 1][3];
    const fRoot = data.results[data.results.length - 1][6];
    const iterationCount = data.results.length;

    document.getElementById('regulaFalsi-root').textContent = root.toFixed(6);
    document.getElementById('regulaFalsi-function-value').textContent = fRoot.toFixed(6);
    document.getElementById('regulaFalsi-iteration-count').textContent = iterationCount;

    // Populate table
    data.results.forEach((result, index) => {
        const row = tableBody.insertRow();
        row.innerHTML = `
            <td>${result[0]}</td>
            <td>${result[1].toFixed(6)}</td>
            <td>${result[2].toFixed(6)}</td>
            <td>${result[3].toFixed(6)}</td>
            <td>${result[4].toFixed(6)}</td>
            <td>${result[5].toFixed(6)}</td>
            <td>${result[6].toFixed(6)}</td>
        `;
    });

    // Generate and display graph
    plotRegulaFalsiGraph(functionExpr, a, b, root);

    // Show results container
    resultsContainer.style.display = 'block';
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function plotRegulaFalsiGraph(functionExpr, a, b, root) {
    const graphContainer = document.getElementById('regulaFalsi-graph');
    
    // Generate function values
    const margin = Math.abs(b - a) * 0.5;
    const { xValues, yValues } = utils.generateFunctionPoints(functionExpr, a - margin, b + margin, 200);

    // Create traces
    const functionTrace = {
        x: xValues,
        y: yValues,
        type: 'scatter',
        mode: 'lines',
        name: 'f(x)',
        line: {
            color: '#764ba2',
            width: 2
        }
    };

    const rootTrace = {
        x: [root],
        y: [0],
        type: 'scatter',
        mode: 'markers',
        name: 'Root',
        marker: {
            size: 12,
            color: '#ff6b6b',
            symbol: 'star'
        }
    };

    const boundPoint1 = {
        x: [a],
        y: [utils.parseExpression(functionExpr, a)],
        type: 'scatter',
        mode: 'markers',
        name: 'Point a',
        marker: {
            size: 8,
            color: '#51cf66',
            symbol: 'circle'
        }
    };

    const boundPoint2 = {
        x: [b],
        y: [utils.parseExpression(functionExpr, b)],
        type: 'scatter',
        mode: 'markers',
        name: 'Point b',
        marker: {
            size: 8,
            color: '#ffd43b',
            symbol: 'circle'
        }
    };

    const zeroLine = {
        x: [a - margin, b + margin],
        y: [0, 0],
        type: 'scatter',
        mode: 'lines',
        name: 'y=0',
        line: {
            color: '#888',
            width: 1,
            dash: 'dash'
        }
    };

    // Create layout
    const layout = {
        title: 'Regula Falsi Method - Function Graph',
        xaxis: { title: 'x' },
        yaxis: { title: 'f(x)' },
        hovermode: 'closest',
        margin: { l: 70, r: 30, t: 50, b: 50 }
    };

    // Plot graph
    Plotly.newPlot(graphContainer, [functionTrace, zeroLine, boundPoint1, boundPoint2, rootTrace], layout, { responsive: true });
}
