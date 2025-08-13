# Marimo Interactive Data Analysis

Interactive data analysis notebook demonstrating reactive programming with Marimo.

**Author:** 23f3002416@ds.study.iitm.ac.in

## Features

- **Variable Dependencies:** Cells automatically update when upstream values change
- **Interactive Slider Widgets:** Real-time parameter adjustment
- **Dynamic Markdown Output:** Text content that responds to widget state
- **Reactive Visualizations:** Charts that update automatically
- **Statistical Analysis:** Confidence interval calculations with live updates

## Notebook Structure

### Cell Dependencies

1. **Library Imports** - Foundation imports (no dependencies)
2. **Interactive Controls** - Slider widgets for sample size and confidence level
3. **Data Generation & Analysis** - Depends on slider values, generates statistics
4. **Results Display** - Dynamic markdown showing calculated values
5. **Visualizations** - Plots that update based on analysis results
6. **Documentation** - Data flow explanation with current parameter display

### Key Concepts Demonstrated

- **Reactive Execution:** When sliders change, dependent cells re-execute automatically
- **Data Flow:** Clear dependencies ensure consistent state across the notebook
- **Interactive Widgets:** `mo.ui.slider()` provides real-time parameter control
- **Dynamic Content:** Markdown with f-strings updates based on variable state

## Running the Notebook

```bash
# Install dependencies
uv add marimo pandas numpy matplotlib seaborn scipy

# Start Marimo server
uv run marimo edit analysis.py

# Export to HTML
uv run marimo export analysis.py
```

## Technical Implementation

### Interactive Components
- Sample size slider: 50-500 observations
- Confidence level slider: 80%-99%
- Real-time statistical calculations
- Automatic confidence interval updates

### Statistical Analysis
- Normal distribution sampling
- Sample statistics calculation
- Confidence interval computation using t-distribution
- Margin of error analysis

### Visualizations
- Histogram with confidence interval markers
- Confidence level vs margin of error plot
- Automatic re-rendering on parameter changes

## Data Flow Documentation

The notebook demonstrates clear variable dependencies:
- Sliders → Analysis calculations → Results display
- Analysis results → Visualizations
- Sample size → Documentation text

This reactive approach ensures reproducible analysis and eliminates the "out-of-order execution" problems common in traditional notebooks.

---

*Created for TDS Data Visualization Assignment - Interactive Data Analysis with Marimo*