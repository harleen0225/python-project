import streamlit as st
import requests
import pandas as pd
import matplotlib.pyplot as plt

# -----------------------------
# PAGE CONFIGURATION
# -----------------------------
st.set_page_config(
    page_title="Weather Dashboard",
    page_icon="🌤️",
    layout="wide"
)

st.title("🌤️ Weather Data Visualization Dashboard")
st.write("Fetch real-time weather data using OpenWeatherMap API.")

# -----------------------------
# API KEY
# -----------------------------
api_key = st.sidebar.text_input(
    "Enter OpenWeatherMap API Key",
    type="password"
)

# -----------------------------
# CITY INPUT
# -----------------------------
cities_input = st.sidebar.text_area(
    "Enter cities",
    value="Delhi, Mumbai, Chandigarh, Ludhiana, Amritsar"
)

cities = [city.strip() for city in cities_input.split(",") if city.strip()]

# -----------------------------
# FETCH WEATHER DATA
# -----------------------------
def get_weather(city):
    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)

        if response.status_code == 200:
            data = response.json()

            return {
                "City": data["name"],
                "Temperature": data["main"]["temp"],
                "Feels Like": data["main"]["feels_like"],
                "Humidity": data["main"]["humidity"],
                "Pressure": data["main"]["pressure"],
                "Wind Speed": data["wind"]["speed"],
                "Weather": data["weather"][0]["description"].title()
            }

        else:
            st.warning(f"Could not fetch data for {city}")

    except requests.exceptions.RequestException as e:
        st.error(f"Connection error: {e}")

    return None


# -----------------------------
# MAIN PROGRAM
# -----------------------------
if st.sidebar.button("Get Weather Data"):

    if not api_key:
        st.error("Please enter your OpenWeatherMap API key.")

    else:
        weather_data = []

        with st.spinner("Fetching weather data..."):

            for city in cities:
                result = get_weather(city)

                if result:
                    weather_data.append(result)

        # -----------------------------
        # CREATE DATAFRAME
        # -----------------------------
        if weather_data:

            df = pd.DataFrame(weather_data)

            # Remove accidental spaces from column names
            df.columns = df.columns.str.strip()

            st.success("Weather data fetched successfully!")

            # -----------------------------
            # DISPLAY DATA
            # -----------------------------
            st.subheader("📊 Weather Data")

            st.dataframe(
                df,
                use_container_width=True
            )

            # -----------------------------
            # METRICS
            # -----------------------------
            col1, col2, col3, col4 = st.columns(4)

            col1.metric(
                "Average Temperature",
                f"{df['Temperature'].mean():.1f} °C"
            )

            col2.metric(
                "Average Humidity",
                f"{df['Humidity'].mean():.1f} %"
            )

            col3.metric(
                "Maximum Temperature",
                f"{df['Temperature'].max():.1f} °C"
            )

            col4.metric(
                "Minimum Temperature",
                f"{df['Temperature'].min():.1f} °C"
            )

            # -----------------------------
            # TEMPERATURE CHART
            # -----------------------------
            st.subheader("🌡️ Temperature Comparison")

            fig1, ax1 = plt.subplots(figsize=(10, 5))

            ax1.bar(
                df["City"],
                df["Temperature"]
            )

            ax1.set_xlabel("City")
            ax1.set_ylabel("Temperature (°C)")
            ax1.set_title("Temperature by City")

            plt.xticks(rotation=45)
            plt.tight_layout()

            st.pyplot(fig1)

            # -----------------------------
            # HUMIDITY CHART
            # -----------------------------
            st.subheader("💧 Humidity Comparison")

            fig2, ax2 = plt.subplots(figsize=(10, 5))

            ax2.bar(
                df["City"],
                df["Humidity"]
            )

            ax2.set_xlabel("City")
            ax2.set_ylabel("Humidity (%)")
            ax2.set_title("Humidity by City")

            plt.xticks(rotation=45)
            plt.tight_layout()

            st.pyplot(fig2)

            # -----------------------------
            # WIND SPEED CHART
            # -----------------------------
            st.subheader("💨 Wind Speed Comparison")

            fig3, ax3 = plt.subplots(figsize=(10, 5))

            ax3.plot(
                df["City"],
                df["Wind Speed"],
                marker="o"
            )

            ax3.set_xlabel("City")
            ax3.set_ylabel("Wind Speed (m/s)")
            ax3.set_title("Wind Speed by City")

            plt.xticks(rotation=45)
            plt.tight_layout()

            st.pyplot(fig3)

            # -----------------------------
            # WEATHER SUMMARY
            # -----------------------------
            st.subheader("☁️ Weather Conditions")

            for _, row in df.iterrows():

                st.write(
                    f"**{row['City']}** — "
                    f"{row['Weather']} | "
                    f"{row['Temperature']} °C | "
                    f"Humidity: {row['Humidity']}%"
                )

        else:
            st.error("No weather data was received.")