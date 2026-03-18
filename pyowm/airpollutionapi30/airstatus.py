#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.commons import exceptions
from pyowm.utils import formatting, timestamps
from pyowm.weatherapi30 import location


class AirStatus:
    """
    A class representing a dataset about air quality

    :param reference_time: GMT UNIXtime telling when the data has been measured
    :type reference_time: int
    :param location: the *Location* relative to this measurement
    :type location: *Location*
    :param interval: the time granularity of the CO observation
    :type interval: str
    :param air_quality_data: the dataset
    :type air_quality_data: dict
    :param reception_time: GMT UNIXtime telling when the CO observation has
        been received from the OWM Weather API
    :type reception_time: int
    :returns: an *COIndex* instance
    :raises: *ValueError* when negative values are provided as reception time,
      CO samples are not provided in a list

    """

    def __init__(self, reference_time, location, air_quality_data, reception_time):
        if reference_time < 0:
            raise ValueError("'reference_time' must be greater than 0")
        self.ref_time = reference_time
        self.location = location
        if not isinstance(air_quality_data, dict):
            raise ValueError("'air_quality_data' must be a list")
        self.air_quality_data = air_quality_data
        for key, val in air_quality_data.items():
            setattr(self, key, val)
        if reception_time < 0:
            raise ValueError("'reception_time' must be greater than 0")
        self.rec_time = reception_time

    def reference_time(self, timeformat='unix'):
        """
        Returns the GMT time telling when the air quality data have been measured

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00:00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError when negative values are provided

        """
        return formatting.timeformat(self.ref_time, timeformat)

    def reception_time(self, timeformat='unix'):
        """
        Returns the GMT time telling when the air quality data has been received
        from the OWM Weather API

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time
            '*iso*' for ISO8601-formatted string in the format ``YYYY-MM-DD HH:MM:SS+00:00``
            '*date* for ``datetime.datetime`` object instance
        :type timeformat: str
        :returns: an int or a str
        :raises: ValueError when negative values are provided

        """
        return formatting.timeformat(self.rec_time, timeformat)


    @classmethod
    def from_dict(cls, the_dict):
        """
        Parses an *AirStatus* instance or `list` of instances out of a data dictionary.

        :param the_dict: the input dictionary
        :type the_dict: `dict`
        :returns: a *AirStatus* instance or ``list` of such instances
        :raises: *ParseAPIResponseError* if it is impossible to find or parse the data needed to build the result

        """
        if isinstance(the_dict, list):
            return [cls.from_dict(item) for item in the_dict]
    
        # Import here to avoid circular imports
        from pyowm.weatherapi30 import location as location_module
        from pyowm.commons import exceptions
    
        # Check for required fields
        if the_dict is None:
            raise exceptions.ParseAPIResponseError("Invalid data structure")
    
        # Extract data from dictionary
        try:
            reference_time = the_dict.get('reference_time')
            reception_time = the_dict.get('reception_time')
            air_quality_data = the_dict.get('air_quality_data')
            location_dict = the_dict.get('location')
        
            # Validate required fields
            if reference_time is None or reception_time is None or \
               air_quality_data is None or location_dict is None:
                raise exceptions.ParseAPIResponseError("Invalid data structure")
        
            # Convert location dict to Location object
            loc = location_module.Location.from_dict(location_dict)
        
            # Create and return AirStatus instance
            return cls(reference_time, loc, air_quality_data, reception_time)
        except (KeyError, ValueError, AttributeError) as e:
            raise exceptions.ParseAPIResponseError("Invalid data structure")

    def to_dict(self):
        """Dumps object to a dictionary

        :returns: a `dict`

        """
        return {"reference_time": self.ref_time,
                "location": self.location.to_dict(),
                "air_quality_data": self.air_quality_data,
                "reception_time": self.rec_time}

    def __repr__(self):
        return "<%s.%s - reference time=%s, reception time=%s, location=%s" % (
                    __name__,
                    self.__class__.__name__,
                    self.reference_time('iso'),
                    self.reception_time('iso'),
                    str(self.location))
