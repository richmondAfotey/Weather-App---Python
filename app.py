import tkinter as tk
import requests

# 1. Define the function that fetches data, updates the GUI, and handles errors
def get_weather():
    API_KEY = "50ef65b06fc4107a3c2227d39956c217"
    
    # Extract the city text from the entry box
    city = city_entry.get()
    
    # Define the API endpoint URL
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    
    try:
        # Try to connect to the internet and fetch the response
        response = requests.get(url)
        weather_data = response.json()
        
        # Check if the API successfully found the city (status code 200 means OK)
        if response.status_code == 200:
            temperature = weather_data['main']['temp']
            humidity = weather_data['main']['humidity']
            condition = weather_data['weather'][0]['description']
            wind_speed = weather_data['wind']['speed']
            
            # Update labels dynamically with real data
            temp_label.config(text=f"{temperature}°C")
            condition_label.config(text=f"Condition: {condition.title()}")
            humidity_label.config(text=f"Humidity: {humidity}%")
            wind_label.config(text=f"Wind Speed: {wind_speed} m/s")
        else:
            # If the server responds but city wasn't found (like a 404 error)
            temp_label.config(text="Error")
            condition_label.config(text="City Not Found!")
            humidity_label.config(text="Humidity: --%")
            wind_label.config(text="Wind Speed: -- m/s")
            
    except requests.ConnectionError:
        # This block triggers if there is absolutely no internet connection available
        temp_label.config(text="Error")
        condition_label.config(text="No Internet Connection!")

# 2. Create the main application window
root = tk.Tk()
root.title("Weather App")
root.geometry("400x500")

# 3. Add an Entry widget (where the user types the city)
city_entry = tk.Entry(root, font=("Helvetica", 14), width=20)
city_entry.pack(pady=20)

# 4. Add a Search Button
search_button = tk.Button(root, text="Get Weather", font=("Helvetica", 12, "bold"), command=get_weather)
search_button.pack(pady=10)

# 5. Add Labels for Weather Data
temp_label = tk.Label(root, text="--°C", font=("Helvetica", 40, "bold"))
temp_label.pack(pady=10)

condition_label = tk.Label(root, text="Condition: --", font=("Helvetica", 14, "italic"))
condition_label.pack(pady=5)

humidity_label = tk.Label(root, text="Humidity: --%", font=("Helvetica", 12))
humidity_label.pack(pady=5)

wind_label = tk.Label(root, text="Wind Speed: -- m/s", font=("Helvetica", 12))
wind_label.pack(pady=5)

# 6. Start the application loop
root.mainloop()