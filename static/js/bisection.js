// bisection.js - Handle Bisection Method

document.addEventListener('DOMContentLoaded', function() {
    const bisectionForm = document.getElementById('bisectionForm');
    bisectionForm.addEventListener('submit', handleBisectionSubmit);
});

async function handleBisectionSubmit(e) {
    e.preventDefault();

    // Get form values
    const functionExpr = document.getElementById('bisection-function').value;
    const leftBound = parseFloat(document.getElementById('bisection-leftBound').value);
    const rightBound = parseFloat(document.getElementById('bisection-rightBound').value);
    const tolerance = parseFloat(document.getElementById('bisection-tolerance').value);
    const iterations = parseInt(document.getElementById('bisection-iterations').value);

    // Validation
    if (!functionExpr.trim()) {
        utils.showError('bisection-results', 'Please enter a function');
        return;
    }

    if (leftBound >= rightBound) {
        utils.showError('bisection-results', 'Left bound must be less than right bound');
        return;
    }

    // Clear previous errors
    const form = document.getElementById('bisectionForm');
    utils.clearErrors(form.parentElement);

    try {
        // Call API endpoint
        const response = await fetch('/api/bisection', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                function: functionExpr,
                leftBound: leftBound,
                rightBound: rightBound,
                tolerance: tolerance,
                iterations: iterations
            })
        });

        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.error || 'Failed to solve equation');
        }

        const data = await response.json();
        displayBisectionResults(data, functionExpr, leftBound, rightBound);

    } catch (error) {
        console.error('Error:', error);
        utils.showError('bisection', error.message);
    }
}

function displayBisectionResults(data, functionExpr, leftBound, rightBound) {
    const resultsContainer = document.getElementById('bisection-results');
    const tableBody = document.getElementById('bisection-table-body');

    // Clear previous results
    tableBody.innerHTML = '';

    // Update statistics
    const root = data.results[data.results.length - 1][3];
    const fRoot = data.results[data.results.length - 1][6];
    const iterationCount = data.results.length;

    document.getElementById('bisection-root').textContent = root.toFixed(6);
    document.getElementById('bisection-function-value').textContent = fRoot.toFixed(6);
    document.getElementById('bisection-iteration-count').textContent = iterationCount;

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
    plotBisectionGraph(functionExpr, leftBound, rightBound, root);

    // Show results container
    resultsContainer.style.display = 'block';
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
}

function plotBisectionGraph(functionExpr, leftBound, rightBound, root) {
    const graphContainer = document.getElementById('bisection-graph');
    
    // Generate function values
    const { xValues, yValues } = utils.generateFunctionPoints(functionExpr, leftBound - 1, rightBound + 1, 200);

    // Create traces
    const functionTrace = {
        x: xValues,
        y: yValues,
        type: 'scatter',
        mode: 'lines',
        name: 'f(x)',
        line: {
            color: '#667eea',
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

    const zeroLine = {
        x: [leftBound - 1, rightBound + 1],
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
        title: 'Bisection Method - Function Graph',
        xaxis: { title: 'x' },
        yaxis: { title: 'f(x)' },
        hovermode: 'closest',
        margin: { l: 70, r: 30, t: 50, b: 50 }
    };

    // Plot graph
    Plotly.newPlot(graphContainer, [functionTrace, zeroLine, rootTrace], layout, { responsive: true });
}
