import React from 'react';
import './Forecast.css';

function Forecast({ forecast }) {
  // Get one forecast per day (every 8th item since data is every 3 hours)
  const dailyForecasts = forecast.list.filter((item, index) => index % 8 === 0).slice(0, 5);

  const getDayName = (timestamp) => {
    const date = new Date(timestamp * 1000);
    return date.toLocaleDateString('en-US', { weekday: 'short' });
  };

  return (
    <div className="forecast">
      <h3 className="forecast-title">5-Day Forecast</h3>
      <div className="forecast-container">
        {dailyForecasts.map((day, index) => (
          <div key={index} className="forecast-item">
            <div className="forecast-day">{getDayName(day.dt)}</div>
            <img
              src={`https://openweathermap.org/img/wn/${day.weather[0].icon}@2x.png`}
              alt={day.weather[0].description}
              className="forecast-icon"
            />
            <div className="forecast-temp">
              {Math.round(day.main.temp)}°C
            </div>
            <div className="forecast-desc">
              {day.weather[0].description}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Forecast;
