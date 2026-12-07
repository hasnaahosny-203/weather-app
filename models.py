import json


class WeatherReport:
    """Stores the parsed weather data for one city."""

    def __init__(self, city, country, temp, feels_like,
                 humidity, wind_speed, description):
        self.city = city
        self.country = country
        self.temp = temp
        self.feels_like = feels_like
        self.humidity = humidity
        self.wind_speed = wind_speed
        self.description = description

    @classmethod
    def from_json(cls, data):
        return cls(
            city=data["name"],
            country=data["sys"]["country"],
            temp=data["main"]["temp"],
            feels_like=data["main"]["feels_like"],
            humidity=data["main"]["humidity"],
            wind_speed=data["wind"]["speed"],
            description=data["weather"][0]["description"],
        )

    def to_dict(self):
        return self.__dict__.copy()

    def save_json(self, path="last_report.json"):
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.to_dict(), f, indent=2, ensure_ascii=False)

    def summary(self):
        return (
            f"{'=' * 36}\n"
            f"  Weather in {self.city}, {self.country}\n"
            f"{'=' * 36}\n"
            f"  Condition  : {self.description.title()}\n"
            f"  Temp       : {self.temp:.1f} °C\n"
            f"  Feels like : {self.feels_like:.1f} °C\n"
            f"  Humidity   : {self.humidity}%\n"
            f"  Wind       : {self.wind_speed} m/s\n"
            f"{'=' * 36}"
        )