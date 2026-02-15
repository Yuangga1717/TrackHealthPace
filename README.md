🏃 TrackHealthPace

TrackHealthPace is a simple running performance evaluation tool that helps you monitor progress, training load, and potential injury risk using your running data.

This project analyzes your running records based on:

🗓 Date

🏃 Pace

📏 Distance (km)

⛰ Elevation Gain (m)

The tool provides trend analysis, weekly workload monitoring, and performance correlation insights.

📊 Features
1️⃣ Pace Trend Analysis

Evaluate whether your pace is improving over time.

Detects pace trends (improving or slowing)

Visualizes pace progression

Helps monitor consistency and endurance development

This helps answer:
👉 Am I getting faster?



2️⃣ Weekly Distance & Injury Risk Indicator

Tracks total weekly distance and evaluates training load changes.

Weekly mileage calculation

Detects sudden increases in training volume

Flags potential overtraining risks

The logic follows basic training principles such as:

Avoid increasing weekly mileage too rapidly

Monitor spikes in workload that may increase injury risk

This helps answer:
👉 Am I increasing my training safely?



3️⃣ Pace vs Elevation Gain Correlation

Analyzes how your pace is affected by elevation gain.

Calculates correlation between pace and elevation gain

Indicates how well you manage uphill running

Useful for trail runners and hiking runners

This helps answer:
👉 How well do I maintain pace on hilly routes?


The code:

Loads the Excel file

Cleans and validates data

Aggregates weekly distance

Computes:

Pace trend (linear regression)

Weekly mileage change

Correlation between pace and elevation gain

Generates summary output and visualizations

📈 Output
The program will generate:


Pace trend graph


Weekly mileage chart


Injury risk warning (if detected)


Correlation coefficient between pace and elevation


Summary performance report



⚙️ Requirements


Python 3.9+


pandas


numpy


matplotlib


openpyxl


scipy



🎯 Purpose
This project is designed for:


Recreational runners


Trail runners


Athletes tracking performance


Anyone who wants a simple self-evaluation running tool

