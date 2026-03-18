#!/usr/bin/env python
# -*- coding: utf-8 -*-

import time
from pyowm.commons import exceptions
from pyowm.utils import formatting


#!/usr/bin/env python
# -*- coding: utf-8 -*-

import time
import datetime
from pyowm.commons import exceptions
from pyowm.utils import formatting


class StationHistory:
    """
    A class representing historic weather measurements collected by a
    meteostation. Three types of historic meteostation data can be obtained by
    the OWM Weather API: ticks (one data chunk per minute) data, hourly and daily
    data.

    :param station_id: the numeric ID of the meteostation
    :type station_id: int
    :param interval: the time granularity of the meteostation data history
    :type interval: str
    :param reception_time: GMT UNIXtime of the data reception from the OWM web
         API
    :type reception_time: int
    :param measurements: a dictionary containing raw weather measurements
    :type measurements: dict
    :returns: a *StationHistory* instance
    :raises: *ValueError* when the supplied value for reception time is
        negative
    """

    def __init__(self, station_id, interval, reception_time, measurements):
        """TODO: Implement this function"""
        if reception_time < 0:
            raise ValueError("Reception time must be non-negative")
        self._station_id = station_id
        self._interval = interval
        self._reception_time = reception_time
        self._measurements = measurements

    def reception_time(self, timeformat='unix'):
        """Returns the GMT time telling when the meteostation history data was
           received from the OWM Weather API

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError

        """
        """TODO: Implement this function"""
        if timeformat == 'unix':
            return self._reception_time
        elif timeformat == 'iso':
            return time.strftime('%Y-%m-%d %H:%M:%S+00', time.gmtime(self._reception_time))
        elif timeformat == 'date':
            return datetime.datetime.fromtimestamp(self._reception_time)
        else:
            raise ValueError("Invalid timeformat value")

    @classmethod
    def from_dict(cls, d):
        """
        Parses a *StationHistory* instance out of a data dictionary. Only certain properties of the data dictionary
        are used: if these properties are not found or cannot be parsed, an exception is issued.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: a *StationHistory* instance or ``None`` if no data is available
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the
            data needed to build the result, *APIResponseError* if the input dict embeds an HTTP status error

        """
        """TODO: Implement this function"""
        if d is None:
            return None
        
        # Check if the dict contains an HTTP error
        if 'cod' in d and 'message' in d:
            try:
                code = int(d.get('cod'))
                if code != 200:
                    raise exceptions.APIResponseError(d.get('message'), code)
            except (ValueError, TypeError):
                pass
        
        try:
            station_id = d.get('ID')
            interval = d.get('interval')
            reception_time = d.get('reception_time')
            measurements = d.get('measurements')
            
            if station_id is None:
                raise exceptions.ParseAPIResponseError("'ID' key not found")
            if interval is None:
                raise exceptions.ParseAPIResponseError("'interval' key not found")
            if reception_time is None:
                raise exceptions.ParseAPIResponseError("'reception_time' key not found")
            if measurements is None:
                raise exceptions.ParseAPIResponseError("'measurements' key not found")
            
            return cls(station_id, interval, reception_time, measurements)
        except (TypeError, KeyError) as e:
            raise exceptions.ParseAPIResponseError(str(e))

    def to_dict(self):
        """Dumps object to a dictionary

        :returns: a `dict`

        """
        """TODO: Implement this function"""
        return {
            'ID': self._station_id,
            'interval': self._interval,
            'reception_time': self._reception_time,
            'measurements': self._measurements
        }

    def __repr__(self):
        """TODO: Implement this function"""
        return "StationHistory(station_id=%s, interval=%s, reception_time=%s, measurements=%s)" % (
            self._station_id, self._interval, self._reception_time, self._measurements)