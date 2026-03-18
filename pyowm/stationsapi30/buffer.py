#!/usr/bin/env python
# -*- coding: utf-8 -*-

import copy
import json
from pyowm.stationsapi30.measurement import Measurement
from pyowm.utils import timestamps, formatting


class Buffer:
    station_id = None
    created_at = None
    measurements = None

    def __init__(self, station_id):
        """TODO: Implement this function"""
        self.station_id = station_id
        self.created_at = formatting.utcnow()
        self.measurements = []

    def creation_time(self, timeformat='unix'):
        """Returns the UTC time of creation of this aggregated measurement

        :param timeformat: the format for the time value. May be:
            '*unix*' (default) for UNIX time, '*iso*' for ISO8601-formatted
            string in the format ``YYYY-MM-DD HH:MM:SS+00`` or `date` for
            a ``datetime.datetime`` object
        :type timeformat: str
        :returns: an int or a str or a ``datetime.datetime`` object or None
        :raises: ValueError

        """
        """TODO: Implement this function"""
        if self.created_at is None:
            return None
        if timeformat == 'unix':
            return int(formatting.unixtime(self.created_at))
        elif timeformat == 'iso':
            return formatting.isoformat(self.created_at)
        elif timeformat == 'date':
            return self.created_at
        else:
            raise ValueError("Invalid time format. Must be 'unix', 'iso', or 'date'")

    def append(self, measurement):
        """
        Appends the specified ``Measurement`` object to the buffer
        :param measurement: a ``measurement.Measurement`` instance

        """
        """TODO: Implement this function"""
        if measurement is not None:
            self.measurements.append(measurement)

    def append_from_dict(self, the_dict):
        """
        Creates a ``measurement.Measurement`` object from the supplied dict
        and then appends it to the buffer
        :param the_dict: dict

        """
        """TODO: Implement this function"""
        if the_dict is not None:
            measurement = Measurement.from_dict(the_dict)
            self.append(measurement)

    def append_from_json(self, json_string):
        """
        Creates a ``measurement.Measurement`` object from the supplied JSON string
        and then appends it to the buffer
        :param json_string: the JSON formatted string

        """
        """TODO: Implement this function"""
        if json_string is not None:
            the_dict = json.loads(json_string)
            self.append_from_dict(the_dict)

    def empty(self):
        """
        Drops all measurements of this buffer instance

        """
        """TODO: Implement this function"""
        self.measurements = []

    def sort_chronologically(self):
        """
        Sorts the measurements of this buffer in chronological order

        """
        """TODO: Implement this function"""
        self.measurements.sort(key=lambda m: m.time)

    def sort_reverse_chronologically(self):
        """
        Sorts the measurements of this buffer in reverse chronological order

        """
        """TODO: Implement this function"""
        self.measurements.sort(key=lambda m: m.time, reverse=True)

    def __len__(self):
        """TODO: Implement this function"""
        return len(self.measurements)

    def __iter__(self):
        """TODO: Implement this function"""
        return iter(self.measurements)

    def __add__(self, other):
        """TODO: Implement this function"""
        if isinstance(other, Buffer):
            new_buffer = Buffer(self.station_id)
            new_buffer.measurements = self.measurements + other.measurements
            return new_buffer
        return NotImplemented

    def __contains__(self, measurement):
        """TODO: Implement this function"""
        return measurement in self.measurements

    def __repr__(self):
        """TODO: Implement this function"""
        return "Buffer(station_id=%s, created_at=%s, measurements=%d)" % (
            self.station_id,
            self.creation_time('iso') if self.created_at else None,
            len(self.measurements)
        )
