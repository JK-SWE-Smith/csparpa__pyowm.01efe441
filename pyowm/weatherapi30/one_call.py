from typing import Union, Optional, List

from pyowm.commons import exceptions
from pyowm.utils import geo
from pyowm.weatherapi30.weather import Weather
from pyowm.weatherapi30.national_weather_alert import NationalWeatherAlert


class OneCall:

    def __init__(self, lat: Union[int, float], lon: Union[int, float],
        timezone: str, current: Weather, forecast_minutely: Optional[List[
        Weather]]=None, forecast_hourly: Optional[List[Weather]]=None,
        forecast_daily: Optional[List[Weather]]=None,
        national_weather_alerts: Optional[list]=None) ->None:
        """TODO: Implement this function"""
        self.lat = lat
        self.lon = lon
        self.timezone = timezone
        self.current = current
        self.forecast_minutely = forecast_minutely or []
        self.forecast_hourly = forecast_hourly or []
        self.forecast_daily = forecast_daily or []
        self.national_weather_alerts = national_weather_alerts or []

    def __repr__(self):
        """TODO: Implement this function"""
        return "OneCall(lat=%s, lon=%s, timezone=%s, current=%s, " \
               "forecast_minutely=%s, forecast_hourly=%s, forecast_daily=%s, " \
               "national_weather_alerts=%s)" % (
                   self.lat, self.lon, self.timezone, self.current,
                   self.forecast_minutely, self.forecast_hourly,
                   self.forecast_daily, self.national_weather_alerts)

    def to_geopoint(self):
        """
        Returns the geoJSON compliant representation of the place for this One Call

        :returns: a ``pyowm.utils.geo.Point`` instance

        """
        """TODO: Implement this function"""
        return geo.Point(self.lat, self.lon)

    @classmethod
    def from_dict(cls, the_dict: dict):
        """
        Parses a *OneCall* instance out of a data dictionary. Only certain properties of the data dictionary
        are used: if these properties are not found or cannot be parsed, an exception is issued.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: a *OneCall* instance or ``None`` if no data is available
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the
            data needed to build the result, *APIResponseError* if the input dict embeds an HTTP status error

        """
        """TODO: Implement this function"""
        if not the_dict:
            return None
        
        # Check for required fields
        if 'lat' not in the_dict or 'lon' not in the_dict:
            raise exceptions.ParseAPIResponseError(
                "Impossible to parse OneCall from dict: missing 'lat' or 'lon'")
        
        # Parse current weather
        current = None
        if 'current' in the_dict:
            current = Weather(the_dict.get('current'))
        
        # Parse minutely forecast
        forecast_minutely = None
        if 'minutely' in the_dict:
            forecast_minutely = [Weather(item) for item in the_dict.get('minutely', [])]
        
        # Parse hourly forecast
        forecast_hourly = None
        if 'hourly' in the_dict:
            forecast_hourly = [Weather(item) for item in the_dict.get('hourly', [])]
        
        # Parse daily forecast
        forecast_daily = None
        if 'daily' in the_dict:
            forecast_daily = [Weather(item) for item in the_dict.get('daily', [])]
        
        # Parse national weather alerts
        national_weather_alerts = None
        if 'alerts' in the_dict:
            national_weather_alerts = [NationalWeatherAlert(item) for item in the_dict.get('alerts', [])]
        
        return cls(
            lat=the_dict.get('lat'),
            lon=the_dict.get('lon'),
            timezone=the_dict.get('timezone', 'UTC'),
            current=current,
            forecast_minutely=forecast_minutely,
            forecast_hourly=forecast_hourly,
            forecast_daily=forecast_daily,
            national_weather_alerts=national_weather_alerts
        )
