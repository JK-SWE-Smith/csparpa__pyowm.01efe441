#!/usr/bin/env python
# -*- coding: utf-8 -*-

from operator import itemgetter
from pyowm.utils import measurables


class Historian:
    """
    A class providing convenience methods for manipulating meteostation weather
    history data. The class encapsulates a *StationHistory* instance and
    provides abstractions on the top of it in order to let programmers exploit
    meteostation weather history data in a human-friendly fashion

    :param station_history: a *StationHistory* instance
    :type station_history: *StationHistory*
    :returns: a *Historian* instance
    """

    def __init__(self, station_history):
        """TODO: Implement this function"""
        self._station_history = station_history

    def temperature_series(self, unit='kelvin'):
        """Returns the temperature time series relative to the meteostation, in
        the form of a list of tuples, each one containing the couple
        timestamp-value

        :param unit: the unit of measure for the temperature values. May be
            among: '*kelvin*' (default), '*celsius*' or '*fahrenheit*'
        :type unit: str
        :returns: a list of tuples
        :raises: ValueError when invalid values are provided for the unit of
            measure
        """
        """TODO: Implement this function"""
        if unit not in ('kelvin', 'celsius', 'fahrenheit'):
            raise ValueError("Invalid value for unit of measure")
        
        temperature_data = self._station_history.get_temperature()
        if unit == 'kelvin':
            return temperature_data
        elif unit == 'celsius':
            return [(ts, ts_value - 273.15 if ts_value is not None else None) for ts, ts_value in temperature_data]
        elif unit == 'fahrenheit':
            return [(ts, (ts_value - 273.15) * 9.0 / 5.0 + 32.0 if ts_value is not None else None) for ts, ts_value in temperature_data]

    def humidity_series(self):
        """Returns the humidity time series relative to the meteostation, in
        the form of a list of tuples, each one containing the couple
        timestamp-value

        :returns: a list of tuples
        """
        """TODO: Implement this function"""
        return self._station_history.get_humidity()

    def pressure_series(self):
        """Returns the atmospheric pressure time series relative to the
        meteostation, in the form of a list of tuples, each one containing the
        couple timestamp-value

        :returns: a list of tuples
        """
        """TODO: Implement this function"""
        return self._station_history.get_pressure()

    def rain_series(self):
        """Returns the precipitation time series relative to the
        meteostation, in the form of a list of tuples, each one containing the
        couple timestamp-value

        :returns: a list of tuples
        """
        """TODO: Implement this function"""
        return self._station_history.get_rain()

    def wind_series(self):
        """Returns the wind speed time series relative to the
        meteostation, in the form of a list of tuples, each one containing the
        couple timestamp-value

        :returns: a list of tuples
        """
        """TODO: Implement this function"""
        wind_data = self._station_history.get_wind()
        return [(ts, ws.get('speed', 0)) if ws is not None else (ts, None) for ts, ws in wind_data]

    def max_temperature(self, unit='kelvin'):
        """Returns a tuple containing the max value in the temperature
        series preceded by its timestamp
        
        :param unit: the unit of measure for the temperature values. May be
            among: '*kelvin*' (default), '*celsius*' or '*fahrenheit*'
        :type unit: str
        :returns: a tuple
        :raises: ValueError when invalid values are provided for the unit of
            measure or the measurement series is empty
        """
        """TODO: Implement this function"""
        if unit not in ('kelvin', 'celsius', 'fahrenheit'):
            raise ValueError("Invalid value for unit of measure")
        
        series = self.temperature_series(unit)
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return max(series, key=itemgetter(1))

    def min_temperature(self, unit='kelvin'):
        """Returns a tuple containing the min value in the temperature
        series preceded by its timestamp
        
        :param unit: the unit of measure for the temperature values. May be
            among: '*kelvin*' (default), '*celsius*' or '*fahrenheit*'
        :type unit: str
        :returns: a tuple
        :raises: ValueError when invalid values are provided for the unit of
            measure or the measurement series is empty
        """
        """TODO: Implement this function"""
        if unit not in ('kelvin', 'celsius', 'fahrenheit'):
            raise ValueError("Invalid value for unit of measure")
        
        series = self.temperature_series(unit)
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return min(series, key=itemgetter(1))

    def average_temperature(self, unit='kelvin'):
        """Returns the average value in the temperature series
        
        :param unit: the unit of measure for the temperature values. May be
            among: '*kelvin*' (default), '*celsius*' or '*fahrenheit*'
        :type unit: str
        :returns: a float
        :raises: ValueError when invalid values are provided for the unit of
            measure or the measurement series is empty
        """
        """TODO: Implement this function"""
        if unit not in ('kelvin', 'celsius', 'fahrenheit'):
            raise ValueError("Invalid value for unit of measure")
        
        series = self.temperature_series(unit)
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return self._average(series)

    def max_humidity(self):
        """Returns a tuple containing the max value in the humidity
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.humidity_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return max(series, key=itemgetter(1))

    def min_humidity(self):
        """Returns a tuple containing the min value in the humidity
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.humidity_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return min(series, key=itemgetter(1))

    def average_humidity(self):
        """Returns the average value in the humidity series

        :returns: a float
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.humidity_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return self._average(series)

    def max_pressure(self):
        """Returns a tuple containing the max value in the pressure
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.pressure_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return max(series, key=itemgetter(1))

    def min_pressure(self):
        """Returns a tuple containing the min value in the pressure
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.pressure_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return min(series, key=itemgetter(1))

    def average_pressure(self):
        """Returns the average value in the pressure series

        :returns: a float
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.pressure_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return self._average(series)

    def max_rain(self):
        """Returns a tuple containing the max value in the rain
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.rain_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return max(series, key=itemgetter(1))

    def min_rain(self):
        """Returns a tuple containing the min value in the rain
        series preceded by its timestamp

        :returns: a tuple
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.rain_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return min(series, key=itemgetter(1))

    def average_rain(self):
        """Returns the average value in the rain series

        :returns: a float
        :raises: ValueError when the measurement series is empty
        """
        """TODO: Implement this function"""
        series = self.rain_series()
        series = self._purge_none_samples(series)
        if not series:
            raise ValueError("The measurement series is empty")
        
        return self._average(series)

    def _purge_none_samples(self, list_of_tuples):
        """TODO: Implement this function"""
        return [(ts, val) for ts, val in list_of_tuples if val is not None]

    def _average(self, list_of_tuples):
        """TODO: Implement this function"""
        values = [val for ts, val in list_of_tuples]
        return sum(values) / len(values)

    def __repr__(self):
        """TODO: Implement this function"""
        return "<Historian - %s>" % repr(self._station_history)
