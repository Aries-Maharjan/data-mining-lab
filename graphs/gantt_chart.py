import plotly.express as px
import pandas as pd

# 1. Define the exact grid line dates
grid_dates = ["2026-05-18", "2026-07-20", "2026-09-15", "2026-11-10", "2027-01-01", "2027-03-12"]
grid_labels = ["18 May", "20 July", "15 Sept", "10 Nov", "1 Jan", "12 Mar"]

# 2. Structure the task data (Fixed the missing 'Start=' key for Designing)
data = [
    dict(Task="Planning",      Start="2026-05-18", End="2026-06-04", Label="14"),
    dict(Task="Research",      Start="2026-06-04", End="2026-07-20", Label="22"),
    dict(Task="Designing",     Start="2026-07-22", End="2026-09-15", Label="50"),
    dict(Task="Coding",        Start="2026-07-24", End="2027-01-24", Label="180"),
    dict(Task="Documentation", Start="2026-06-08", End="2027-02-08", Label="210"),
    dict(Task="Testing",       Start="2026-12-25", End="2027-02-28", Label="42"),   
]

df = pd.DataFrame(data)

# 3. Use px.timeline for native, foolproof date bar rendering
fig = px.timeline(
    df, 
    x_start="Start", 
    x_end="End", 
    y="Task", 
    text="Label"
)

# 4. Apply your precise styling layout
fig.update_traces(
    marker_color='#FF6F1E',
    width=0.4,
    textposition='inside',
    insidetextanchor='middle',
    textfont=dict(color='black', size=14, family="Arial, sans-serif", weight="bold"),
    hoverinfo='skip'
)

fig.update_layout(
    xaxis=dict(
        title=dict(text="Date", font=dict(color="#999999", size=16)),
        type='date',
        tickmode='array',
        tickvals=grid_dates,
        ticktext=grid_labels,
        side='top',
        gridcolor='#E0E0E0',
        zeroline=False,
        showline=False,
        range=["2026-05-01", "2027-03-25"] 
    ),
    yaxis=dict(
        title=dict(text="Activities", font=dict(color="#999999", size=16)),
        gridcolor='rgba(0,0,0,0)', 
        showline=False,
        tickfont=dict(color='#111111', size=13),
        autorange="reversed" # Ensures "Planning" stays at the top
    ),
    plot_bgcolor='white',
    paper_bgcolor='white',
    height=600,
    width=1100,
    margin=dict(t=100, b=50, l=150, r=50)
)

# Launch the chart
fig.show()