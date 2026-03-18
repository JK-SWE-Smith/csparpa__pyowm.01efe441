#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.utils import formatting
from pyowm.commons import exceptions


#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.utils import formatting
from pyowm.commons import exceptions


class NationalWeatherAlert:
    """
    A class representing a national weather alert . Alerts are provided by major national
    weather warning systems.

    This is the list of such major warning systems:
    https://openweathermap.org/api/one-call-api#listsource

    :param sender: the warning systems's name
    :type sender: str
    :param title: alert event name
    :type title: str
    :param description: description of the alert
    :type description: str
    :param start_time: UTC UNIXtime telling when the event is to start
    :type start_time: int
    :param end_time: UTC UNIXtime telling when the event is to end
    :type end_time: int
    :param tags: list of labels categorizing the event
    :type tags: list of str

    :returns: a *NationalWeatherAlert* instance
    :raises: *ValueError* if any parameter has wrong type
    """

    def __init__(self, sender, title, description, start_time, end_time,
        tags=None):
        """TODO: Implement this function"""
        # Validate types
        if not isinstance(sender, str):
            raise ValueError("sender must be a str")
        if not isinstance(title, str):
            raise ValueError("title must be a str")
        if not isinstance(description, str):
            raise ValueError("description must be a str")
        if not isinstance(start_time, int):
            raise ValueError("start_time must be an int")
        if not isinstance(end_time, int):
            raise ValueError("end_time must be an int")
        if tags is not None and not isinstance(tags, list):
            raise ValueError("tags must be a list")

        self._sender = sender
        self._title = title
        self._description = description
        self._start_time = start_time
        self._end_time = end_time
        self._tags = tags if tags is not None else []

    def start_time(self, timeformat='unix'):
        """
        Returns the UTC start time of the weather alert event

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError when negative values are provided

        """
        """TODO: Implement this function"""
        if self._start_time < 0:
            raise ValueError("Negative start time value")
        return formatting.timeformat(self._start_time, timeformat)

    def end_time(self, timeformat='unix'):
        """
        Returns the UTC end time of the weather alert event

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError when negative values are provided

        """
        """TODO: Implement this function"""
        if self._end_time < 0:
            raise ValueError("Negative end time value")
        return formatting.timeformat(self._end_time, timeformat)

    @classmethod
    def from_dict(cls, the_dict):
        """
        Parses a *NationalWeatherAlert* instance out of a data dictionary. Only certain properties of the data dictionary
        are used: if these properties are not found or cannot be parsed, an exception is issued.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: a *NationalWeatherAlert* instance or ``None`` if no data is available
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the data needed to build the result

        """
        """TODO: Implement this function"""
        if the_dict is None or not the_dict:
            return None

        try:
            sender = the_dict['sender_name']
            title = the_dict['event']
            description = the_dict['description']
            start_time = the_dict['start']
            end_time = the_dict['end']
            tags = the_dict.get('tags')
        except KeyError as e:
            raise exceptions.ParseAPIResponseError(
                "Impossible to parse NationalWeatherAlert from dict: missing key " + str(e))

        return cls(sender, title, description, start_time, end_time, tags)

    def to_dict(self):
        """Dumps object to a dictionary

        :returns: a `dict`
        """
        """TODO: Implement this function"""
        return {
            'sender_name': self._sender,
            'event': self._title,
            'description': self._description,
            'start': self._start_time,
            'end': self._end_time,
            'tags': self._tags
        }

    def __repr__(self):
        """TODO: Implement this function"""
        return "NationalWeatherAlert(sender=%s, title=%s, description=%s, start_time=%s, end_time=%s, tags=%s)" % (
            self._sender, self._title, self._description, self._start_time, self._end_time, self._tags)
