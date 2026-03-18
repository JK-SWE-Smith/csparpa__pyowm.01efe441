#!/usr/bin/env python
# -*- coding: utf-8 -*-

import time
from pyowm.commons import exceptions
from pyowm.utils import formatting
from pyowm.weatherapi30 import location
from pyowm.weatherapi30 import weather


class Observation:
    """
    A class representing the weather which is currently being observed in a
    certain location in the world. The location is represented by the
    encapsulated *Location* object while the observed weather data are held by
    the encapsulated *Weather* object.

    :param reception_time: GMT UNIXtime telling when the weather obervation has
        been received from the OWM Weather API
    :type reception_time: int
    :param location: the *Location* relative to this observation
    :type location: *Location*
    :param weather: the *Weather* relative to this observation
    :type weather: *Weather*
    :returns: an *Observation* instance
    :raises: *ValueError* when negative values are provided as reception time

    """

    def __init__(self, reception_time, location, weather):
        """TODO: Implement this function"""
        if reception_time < 0:
            raise ValueError("Negative reception time is not allowed")
        self._reception_time = reception_time
        self._location = location
        self._weather = weather

    def reception_time(self, timeformat='unix'):
        """
        Returns the GMT time telling when the observation has been received
          from the OWM Weather API

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError when negative values are provided

        """
        """TODO: Implement this function"""
        if self._reception_time < 0:
            raise ValueError("Negative reception time is not allowed")
        if timeformat == 'unix':
            return self._reception_time
        elif timeformat == 'iso':
            return formatting.timeformat(self._reception_time, 'iso')
        elif timeformat == 'date':
            return formatting.timeformat(self._reception_time, 'date')
        else:
            raise ValueError("Invalid time format")

    @classmethod
    def from_dict(cls, the_dict):
        """
        Parses an *Observation* instance out of a data dictionary. Only certain properties of the data dictionary
        are used: if these properties are not found or cannot be parsed, an exception is issued.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: an *Observation* instance or ``None`` if no data is available
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the
            data needed to build the result, *APIResponseError* if the input dict embeds an HTTP status error

        """
        """TODO: Implement this function"""
        if not the_dict:
            return None
        
        # Extract reception time
        reception_time = the_dict.get('dt')
        if reception_time is None:
            return None
        
        # Extract and parse location
        location_data = the_dict.get('location')
        if location_data:
            loc = location.Location.from_dict(location_data)
        else:
            loc = None
        
        # Extract and parse weather
        weather_data = the_dict.get('weather')
        if weather_data:
            w = weather.Weather.from_dict(weather_data)
        else:
            w = None
        
        return cls(reception_time, loc, w)

    def to_dict(self):
        """Dumps object to a dictionary

        :returns: a `dict`

        """
        """TODO: Implement this function"""
        return {
            'dt': self._reception_time,
            'location': self._location.to_dict() if self._location else None,
            'weather': self._weather.to_dict() if self._weather else None
        }

    def __repr__(self):
        """TODO: Implement this function"""
        return "Observation(reception_time=%s, location=%s, weather=%s)" % (
            self._reception_time, self._location, self._weather)

    @classmethod
    def from_dict_of_lists(cls, the_dict):
        """
        Parses a list of *Observation* instances out of raw input dict containing a list. Only certain properties of
        the data are used: if these properties are not found or cannot be parsed, an error is issued.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: a `list` of *Observation* instances or ``None`` if no data is available
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the
            data needed to build the result, *APIResponseError* if the OWM API returns an HTTP status error

        """
        """TODO: Implement this function"""
        if not the_dict:
            return None
        
        observation_list = the_dict.get('list')
        if not observation_list:
            return None
        
        return [cls.from_dict(item) for item in observation_list]