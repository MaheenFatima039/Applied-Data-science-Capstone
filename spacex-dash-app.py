
# Import required libraries
import pandas as pd
import dash
from dash import html, dcc
from dash.dependencies import Input, Output
import plotly.express as px

# Read the SpaceX data
spacex_df = pd.read_csv("spacex_launch_dash.csv")

max_payload = spacex_df['Payload Mass (kg)'].max()
min_payload = spacex_df['Payload Mass (kg)'].min()

# Create a Dash application
app = dash.Dash(__name__, serve_locally=True)

# Create application layout
app.layout = html.Div(children=[

    # Dashboard title
    html.H1(
        'SpaceX Launch Records Dashboard',
        style={
            'textAlign': 'center',
            'color': '#503D36',
            'fontSize': 40
        }
    ),

    # TASK 1: Add Launch Site Dropdown
    dcc.Dropdown(
        id='site-dropdown',
        options=[
            {'label': 'All Sites', 'value': 'ALL'}
        ] + [
            {'label': site, 'value': site}
            for site in spacex_df['Launch Site'].unique()
        ],
        value='ALL',
        placeholder='Select a Launch Site here',
        searchable=True,
        clearable=False
    ),

    html.Br(),

    # Pie chart
    html.Div(
        dcc.Graph(id='success-pie-chart')
    ),

    html.Br(),

    html.P("Payload range (Kg):"),

    # TASK 3: Add Payload Range Slider
    dcc.RangeSlider(
        id='payload-slider',
        min=0,
        max=10000,
        step=1000,
        marks={
            i: str(i)
            for i in range(0, 10001, 1000)
        },
        value=[
            max(0, float(min_payload)),
            min(10000, float(max_payload))
        ]
    ),

    # Scatter chart
    html.Div(
        dcc.Graph(id='success-payload-scatter-chart')
    )

])


# TASK 2: Callback for Pie Chart
@app.callback(
    Output(
        component_id='success-pie-chart',
        component_property='figure'
    ),
    Input(
        component_id='site-dropdown',
        component_property='value'
    )
)

def get_pie_chart(entered_site):

    if entered_site == 'ALL':

        filtered_df = spacex_df.groupby(
            'Launch Site', as_index=False
        )['class'].sum()

        fig = px.pie(
            filtered_df,
            values='class',
            names='Launch Site',
            title='Total Successful Launches by Site'
        )

        return fig

    else:

        filtered_df = spacex_df[
            spacex_df['Launch Site'] == entered_site
        ]

        outcome_counts = filtered_df['class'].value_counts().reset_index()

        outcome_counts.columns = ['class', 'count']

        fig = px.pie(
            outcome_counts,
            values='count',
            names='class',
            title='Total Success and Failure for ' + entered_site
        )

        return fig


# TASK 4: Callback for Scatter Chart
@app.callback(
    Output(
        component_id='success-payload-scatter-chart',
        component_property='figure'
    ),
    [
        Input(
            component_id='site-dropdown',
            component_property='value'
        ),
        Input(
            component_id='payload-slider',
            component_property='value'
        )
    ]
)

def get_scatter_chart(entered_site, payload_range):

    # Extract minimum and maximum selected payload
    low, high = payload_range

    # Filter data according to selected payload range
    filtered_df = spacex_df[
        (spacex_df['Payload Mass (kg)'] >= low) &
        (spacex_df['Payload Mass (kg)'] <= high)
    ]

    if entered_site != 'ALL':

        filtered_df = filtered_df[
            filtered_df['Launch Site'] == entered_site
        ]

    fig = px.scatter(
        filtered_df,
        x='Payload Mass (kg)',
        y='class',
        color='Booster Version Category',
        title='Correlation between Payload and Success for ' + entered_site
    )

    return fig


# Run the application
if __name__ == '__main__':
    app.run(
        host='0.0.0.0',
        port=8050,
        debug=False
    )
