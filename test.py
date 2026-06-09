import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd

# Example data
df = pd.DataFrame({
    "Category": ["A", "B", "C", "D"],
    "Value": [4, 1, 2, 5]
})

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Simple Dashboard"),
    dcc.Graph(
        id='example-graph',
        figure=px.bar(df, x="Category", y="Value", title="Category Values")
    )
])

if __name__ == '__main__':
    app.run_server(debug=True)