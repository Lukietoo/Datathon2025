# Weather Dashboard

A beautiful, responsive weather dashboard built with React that displays current weather conditions and a 5-day forecast for any city in the world.

![Weather Dashboard](https://img.shields.io/badge/React-18.2.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)

## Features

- **Real-time Weather Data**: Get current weather information for any city
- **5-Day Forecast**: View weather predictions for the next 5 days
- **Beautiful UI**: Modern, gradient-based design with smooth animations
- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Detailed Information**: Displays temperature, humidity, wind speed, pressure, and more
- **Search Functionality**: Easily search for weather in any city worldwide

## Technologies Used

- React 18
- OpenWeatherMap API
- CSS3 with modern layouts (Flexbox & Grid)
- Axios for API requests

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd weather-dashboard
   ```

2. **Install dependencies**
   ```bash
   npm install
   ```

3. **Get an API Key**
   - Sign up for a free account at [OpenWeatherMap](https://openweathermap.org/api)
   - Get your API key from the dashboard
   - Open `src/App.js` and replace `YOUR_API_KEY_HERE` with your actual API key

4. **Run the application**
   ```bash
   npm start
   ```

5. **Build for production**
   ```bash
   npm run build
   ```

## Project Structure

```
weather-dashboard/
├── public/
│   └── index.html
├── src/
│   ├── components/
│   │   ├── WeatherCard.js
│   │   ├── WeatherCard.css
│   │   ├── SearchBar.js
│   │   ├── SearchBar.css
│   │   ├── Forecast.js
│   │   └── Forecast.css
│   ├── App.js
│   ├── App.css
│   ├── index.js
│   └── index.css
├── package.json
└── README.md
```

## Features Breakdown

### WeatherCard Component
- Displays current weather information
- Shows temperature, weather icon, and description
- Includes additional details like humidity, wind speed, and pressure

### SearchBar Component
- Allows users to search for any city
- Clean, modern input design with hover effects

### Forecast Component
- Shows 5-day weather forecast
- Displays daily high temperatures and weather conditions
- Responsive grid layout

## Future Enhancements

- Add geolocation to automatically detect user's location
- Implement hourly forecast
- Add weather maps and radar
- Save favorite locations
- Add unit conversion (Celsius/Fahrenheit)
- Dark mode toggle
- Weather alerts and notifications

## License

MIT License - feel free to use this project for learning and portfolio purposes!

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.
