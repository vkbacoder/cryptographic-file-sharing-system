import matplotlib.pyplot as plt
import seaborn as sns
import dash
import dash_core_components as dcc
import dash_html_components as html
import plotly.express as px

# Data for bar chart
categories = ['Performance', 'Accessibility', 'Best Practices', 'SEO']
scores = [95, 85, 75, 90]

# Create bar chart using matplotlib and seaborn
plt.figure(figsize=(10, 6))
sns.barplot(x=categories, y=scores, palette='viridis')
plt.ylim(0, 100)
plt.title('Performance Evaluation')
plt.ylabel('Scores')
plt.show()

# Metrics to display
metrics = {
    'First Contentful Paint': '0.8 s',
    'Largest Contentful Paint': '1.1 s',
    'Total Blocking Time': '130 ms',
    'Speed Index': '1.2 s',
    'Cumulative Layout Shift': '0.026'
}

# Create Dash app for web dashboard
app = dash.Dash(__name__)

fig = px.bar(x=categories, y=scores, labels={'x': 'Categories', 'y': 'Scores'}, title='Performance Evaluation')

app.layout = html.Div(children=[
    html.H1(children='Performance Dashboard'),
    dcc.Graph(id='bar-chart', figure=fig),
    html.Div(children=[
        html.H2('Metrics'),
        html.Ul([html.Li(f'{metric}: {value}') for metric, value in metrics.items()])
    ])
])

if __name__ == '__main__':
    app.run_server(debug=True)
