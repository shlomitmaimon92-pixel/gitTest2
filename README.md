# gitTest2

A simple interactive dashboard built with [Dash](https://dash.plotly.com/) and [Plotly](https://plotly.com/python/). It displays a bar chart of sample category values in the browser.

## Features

- Web-based dashboard served locally
- Bar chart visualization using Plotly Express
- Sample dataset with four categories (A–D)

## Requirements

- Python 3.8+
- [Dash](https://pypi.org/project/dash/)
- [Plotly](https://pypi.org/project/plotly/)
- [Pandas](https://pypi.org/project/pandas/)

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/shlomitmaimon92-pixel/gitTest2.git
   cd gitTest2
   ```

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # macOS / Linux
   source venv/bin/activate
   ```

3. Install dependencies:

   ```bash
   pip install dash plotly pandas
   ```

## Usage

Run the dashboard:

```bash
python test.py
```

Open your browser and go to [http://127.0.0.1:8050](http://127.0.0.1:8050) to view the chart.

The app runs in debug mode by default, so code changes will reload automatically.

## Project Structure

```
gitTest2/
├── test.py      # Dash app entry point
└── README.md    # Project documentation
```

## License

This project is provided as-is for learning and experimentation.
