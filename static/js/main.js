// Main.js - Handle tab navigation and utility functions

document.addEventListener('DOMContentLoaded', function() {
    setupTabNavigation();
});

// Setup tab navigation
function setupTabNavigation() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const methodSections = document.querySelectorAll('.method-section');

    tabButtons.forEach(button => {
        button.addEventListener('click', function() {
            const methodName = this.getAttribute('data-method');
            
            // Remove active class from all tabs and sections
            tabButtons.forEach(btn => btn.classList.remove('active'));
            methodSections.forEach(section => section.classList.remove('active'));
            
            // Add active class to clicked tab and corresponding section
            this.classList.add('active');
            document.getElementById(methodName).classList.add('active');
        });
    });
}

// Function to parse mathematical expressions
function parseExpression(expr, x) {
    try {
        // Replace mathematical functions and operators
        let expression = expr
            .replace(/\^/g, '**')
            .replace(/x/g, `(${x})`)
            .replace(/sqrt/g, 'Math.sqrt')
            .replace(/sin/g, 'Math.sin')
            .replace(/cos/g, 'Math.cos')
            .replace(/tan/g, 'Math.tan')
            .replace(/log/g, 'Math.log10')
            .replace(/ln/g, 'Math.log')
            .replace(/exp/g, 'Math.exp')
            .replace(/abs/g, 'Math.abs')
            .replace(/π/g, 'Math.PI')
            .replace(/e/g, 'Math.E');
        
        // Use Function instead of eval for safer evaluation
        const func = new Function('Math', `return ${expression}`);
        return func(Math);
    } catch (error) {
        throw new Error(`Invalid expression: ${expr}`);
    }
}

// Function to generate points for graphing
function generateFunctionPoints(expr, start, end, points = 100) {
    const xValues = [];
    const yValues = [];
    const step = (end - start) / points;

    for (let i = 0; i <= points; i++) {
        const x = start + (i * step);
        try {
            const y = parseExpression(expr, x);
            xValues.push(x);
            yValues.push(y);
        } catch (e) {
            console.warn(`Could not evaluate function at x=${x}`);
        }
    }

    return { xValues, yValues };
}

// Function to display error messages
function showError(containerId, message) {
    const container = document.getElementById(containerId);
    const resultContainer = container.parentElement.querySelector('.results-container');
    
    const errorDiv = document.createElement('div');
    errorDiv.className = 'error';
    errorDiv.textContent = `Error: ${message}`;
    
    if (resultContainer) {
        resultContainer.insertBefore(errorDiv, resultContainer.firstChild);
        setTimeout(() => errorDiv.remove(), 5000);
    }
}

// Function to clear previous errors
function clearErrors(parentElement) {
    const errors = parentElement.querySelectorAll('.error');
    errors.forEach(error => error.remove());
}

// Export for use in other files
window.utils = {
    parseExpression,
    generateFunctionPoints,
    showError,
    clearErrors
};
