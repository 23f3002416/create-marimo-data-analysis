import marimo

__generated_with = "0.14.17"
app = marimo.App(width="medium")


@app.cell
def __():
    import marimo as mo
    import pandas as pd
    import numpy as np
    import matplotlib.pyplot as plt
    import seaborn as sns
    
    # Author: 23f3002416@ds.study.iitm.ac.in
    # Interactive Data Analysis Notebook - Variable Dependencies Demo
    return mo, np, pd, plt, sns


@app.cell
def __(mo):
    mo.md("""
    # Interactive Data Analysis with Marimo
    
    **Author:** 23f3002416@ds.study.iitm.ac.in
    
    This notebook demonstrates the reactive nature of Marimo where cells update automatically when dependencies change.
    We'll analyze the relationship between sample size and statistical confidence intervals.
    """)
    return


@app.cell
def __(mo):
    # Interactive slider widget for sample size
    sample_size_slider = mo.ui.slider(
        start=50, 
        stop=500, 
        step=25, 
        value=150,
        label="Sample Size: "
    )
    
    # Interactive slider for confidence level  
    confidence_slider = mo.ui.slider(
        start=0.80,
        stop=0.99,
        step=0.01,
        value=0.95,
        label="Confidence Level: "
    )
    
    mo.md(f"""
    ## Parameter Selection
    
    Adjust the parameters below to see how they affect the analysis:
    
    {sample_size_slider}
    
    {confidence_slider}
    """)
    return confidence_slider, sample_size_slider


@app.cell
def __(np, sample_size_slider, confidence_slider):
    # This cell depends on the slider values above
    # When sliders change, this cell automatically re-executes
    
    sample_size = sample_size_slider.value
    confidence_level = confidence_slider.value
    
    # Generate synthetic data based on sample size
    np.random.seed(42)  # For reproducibility
    data = np.random.normal(loc=100, scale=15, size=sample_size)
    
    # Calculate statistics
    mean_value = np.mean(data)
    std_dev = np.std(data, ddof=1)
    std_error = std_dev / np.sqrt(sample_size)
    
    # Calculate confidence interval
    from scipy import stats
    alpha = 1 - confidence_level
    t_critical = stats.t.ppf(1 - alpha/2, df=sample_size-1)
    margin_error = t_critical * std_error
    ci_lower = mean_value - margin_error
    ci_upper = mean_value + margin_error
    
    # Store results for use in other cells
    analysis_results = {
        'sample_size': sample_size,
        'confidence_level': confidence_level,
        'mean': mean_value,
        'std_dev': std_dev,
        'ci_lower': ci_lower,
        'ci_upper': ci_upper,
        'margin_error': margin_error,
        'data': data
    }
    
    return (
        alpha,
        analysis_results,
        ci_lower,
        ci_upper,
        confidence_level,
        data,
        margin_error,
        mean_value,
        sample_size,
        std_dev,
        std_error,
        stats,
        t_critical,
    )


@app.cell
def __(mo, analysis_results):
    # This cell depends on analysis_results from the previous cell
    # Dynamic markdown output that changes based on widget state
    
    mo.md(f"""
    ## Analysis Results
    
    **Sample Statistics** (automatically updated):
    
    - **Sample Size:** {analysis_results['sample_size']:,} observations
    - **Sample Mean:** {analysis_results['mean']:.2f}
    - **Standard Deviation:** {analysis_results['std_dev']:.2f}
    - **Confidence Level:** {analysis_results['confidence_level']:.0%}
    
    **Confidence Interval:**
    - **Lower Bound:** {analysis_results['ci_lower']:.2f}
    - **Upper Bound:** {analysis_results['ci_upper']:.2f}
    - **Margin of Error:** ±{analysis_results['margin_error']:.2f}
    
    The {analysis_results['confidence_level']:.0%} confidence interval suggests that the true population mean 
    lies between **{analysis_results['ci_lower']:.2f}** and **{analysis_results['ci_upper']:.2f}**.
    
    *Note: This analysis updates reactively as you adjust the sliders above.*
    """)
    return


@app.cell
def __(plt, analysis_results, sns):
    # This cell creates a visualization that depends on the analysis results
    # The plot automatically updates when slider values change
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Histogram of the data
    data = analysis_results['data']
    ax1.hist(data, bins=20, alpha=0.7, color='skyblue', edgecolor='black')
    ax1.axvline(analysis_results['mean'], color='red', linestyle='--', linewidth=2, label='Sample Mean')
    ax1.axvline(analysis_results['ci_lower'], color='orange', linestyle=':', linewidth=2, label='CI Lower')
    ax1.axvline(analysis_results['ci_upper'], color='orange', linestyle=':', linewidth=2, label='CI Upper')
    ax1.set_xlabel('Value')
    ax1.set_ylabel('Frequency')
    ax1.set_title(f'Distribution (n={analysis_results["sample_size"]})')
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Confidence interval visualization
    confidence_levels = [0.80, 0.85, 0.90, 0.95, 0.99]
    margins = []
    
    for cl in confidence_levels:
        alpha = 1 - cl
        t_crit = 2.576 if analysis_results['sample_size'] > 30 else 3.291  # Simplified
        margin = t_crit * (analysis_results['std_dev'] / (analysis_results['sample_size'] ** 0.5))
        margins.append(margin)
    
    ax2.plot(confidence_levels, margins, 'o-', color='green', linewidth=2, markersize=8)
    ax2.axhline(analysis_results['margin_error'], color='red', linestyle='--', 
                label=f'Current: {analysis_results["confidence_level"]:.0%}')
    ax2.axvline(analysis_results['confidence_level'], color='red', linestyle='--', alpha=0.7)
    ax2.set_xlabel('Confidence Level')
    ax2.set_ylabel('Margin of Error')
    ax2.set_title('Confidence Level vs Margin of Error')
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.show()
    
    return ax1, ax2, cl, confidence_levels, fig, margin, margins, t_crit


@app.cell
def __(mo, sample_size_slider):
    # This cell demonstrates how the data flow works between cells
    # It depends on the sample_size_slider value
    
    sample_count = sample_size_slider.value
    
    mo.md(f"""
    ## Data Flow Documentation
    
    **Cell Dependencies in this Notebook:**
    
    1. **Cell 1:** Import libraries (no dependencies)
    2. **Cell 2:** Create interactive sliders (depends on marimo)
    3. **Cell 3:** Generate data and calculate statistics (depends on slider values)
    4. **Cell 4:** Display results (depends on analysis_results from Cell 3)
    5. **Cell 5:** Create visualizations (depends on analysis_results from Cell 3)
    6. **Cell 6:** This documentation cell (depends on sample_size_slider)
    
    **Current Configuration:**
    - Using **{sample_count}** data points for analysis
    - Analysis results automatically update when sliders change
    - Visualizations re-render based on new calculations
    - This text updates when sample size changes
    
    **Key Insight:** Marimo's reactive execution ensures that when you move the sliders, 
    only the dependent cells re-execute, maintaining data consistency throughout the notebook.
    """)
    return (sample_count,)


@app.cell
def __(mo):
    mo.md("""
    ## Conclusion
    
    This interactive notebook demonstrates:
    
    - **Reactive Programming:** Cells automatically update when dependencies change
    - **Interactive Widgets:** Sliders control analysis parameters in real-time
    - **Dynamic Content:** Markdown and visualizations respond to widget state
    - **Data Flow:** Clear dependencies between cells ensure reproducible analysis
    
    **Try adjusting the sliders above to see the reactive updates in action!**
    
    ---
    *Created by: 23f3002416@ds.study.iitm.ac.in*
    """)
    return


if __name__ == "__main__":
    app.run()