# Project: City-Wise Population Map

## Description

This project visualizes global city population data using Python. It uses the GeoPandas library to plot geospatial data, creating both a static map with Matplotlib and interactive maps with Folium. The primary goal is to represent population density visually and allow users to explore the data through interactive tooltips and population-based filtering.

---

## Key Features

- **Static Map**: Generates a static PNG map of cities in India, with points colored according to population size.
- **Interactive Global Map**: Creates an interactive HTML map (`interactive_population_map.html`) where hovering over a city displays its name and population.
- **Filtered Interactive Map**: Generates a second interactive map (`filtered_population_map.html`) showing only cities with a population greater than 1,000,000.
- **Data Cleaning**: The script handles missing population data to ensure visualization accuracy.

---

## Technical Stack

- **Python 3.x**
- **Pandas**: For data loading and manipulation.
- **GeoPandas**: For handling geospatial data and creating the base plots.
- **Shapely**: For geometric objects (used by GeoPandas).
- **Matplotlib**: For creating the static map visualization.
- **Folium**: For generating the interactive HTML maps.

---

## Setup & Installation

To run this project, it is recommended to set up a virtual environment.

1.  **Clone the repository:**

    ```bash
    git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY_NAME.git
    cd YOUR_REPOSITORY_NAME
    ```

2.  **Create and activate a virtual environment:**

    ```bash
    # For Windows
    python -m venv venv
    .\venv\Scripts\activate

    # For macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```

---

## How to Run the Project

1.  Ensure you have the `worldcities.csv` file in the same directory as the script.

2.  Run the main Python script from your terminal:

    ```bash
    python map_generator.py
    ```

3.  After the script finishes, two new files will be created in your project folder:

    - `interactive_population_map.html`: The map with all cities.
    - `filtered_population_map.html`: The map with cities over 1M population.

    You can open these HTML files in any web browser to view the interactive maps.
