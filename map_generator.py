import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt
import folium

# Load the CSV data into a pandas DataFrame
df = pd.read_csv('worldcities.csv')

# --- THIS IS THE FIX ---
# Remove rows where the 'population' column has missing values (NaN)
df.dropna(subset=['population'], inplace=True)
# --------------------

# Let's focus on a single country for a clearer map, for example, India.
df_country = df[df['country'] == 'India'].copy()

# Create a 'geometry' column from the latitude and longitude
df_country['geometry'] = [Point(xy) for xy in zip(df_country['lng'], df_country['lat'])]

# Convert the pandas DataFrame to a GeoDataFrame
gdf = gpd.GeoDataFrame(df_country, geometry='geometry')

# Let's check the first few rows of our GeoDataFrame
print(gdf.head())

# --- Part 1: Static Matplotlib Map ---
# Plotting the cities, with the color of the points representing the population
fig, ax = plt.subplots(1, 1, figsize=(10, 10))
gdf.plot(column='population', ax=ax, legend=True, cmap='viridis', markersize=15,
         legend_kwds={'label': "Population by City", 'orientation': "horizontal"})
plt.title("Population of Cities in India")
plt.xlabel("Longitude")
plt.ylabel("Latitude")
plt.show()


# --- Part 2: Interactive Folium Map ---
# Create a base map centered around India
map_center = [20.5937, 78.9629] # Latitude and Longitude for the center of India
m = folium.Map(location=map_center, zoom_start=5)

# Add points to the map for each city
for idx, row in gdf.iterrows():
    folium.CircleMarker(
        location=[row['lat'], row['lng']],
        radius=5,
        color='blue',
        fill=True,
        fill_color='blue',
        fill_opacity=0.6,
        tooltip=f"City: {row['city']}<br>Population: {int(row['population'])}"
    ).add_to(m)

# Save the map to an HTML file
m.save('interactive_population_map.html')


# --- Part 3: Filtered Interactive Map ---
# Set a population threshold
population_threshold = 1000000  # 1 million

# Filter the GeoDataFrame
gdf_filtered = gdf[gdf['population'] > population_threshold]

print(f"\nShowing {len(gdf_filtered)} cities with a population greater than {population_threshold}")

# Create a new base map
m_filtered = folium.Map(location=map_center, zoom_start=5)

# Add points for the filtered cities
for idx, row in gdf_filtered.iterrows():
    folium.CircleMarker(
        location=[row['lat'], row['lng']],
        radius=8,
        color='red',
        fill=True,
        fill_color='red',
        fill_opacity=0.7,
        tooltip=f"City: {row['city']}<br>Population: {int(row['population'])}"
    ).add_to(m_filtered)

# Save the filtered map
m_filtered.save('filtered_population_map.html')

# Final confirmation message
print("\nSuccessfully created both interactive maps!")
print("Check your folder for 'interactive_population_map.html' and 'filtered_population_map.html'")