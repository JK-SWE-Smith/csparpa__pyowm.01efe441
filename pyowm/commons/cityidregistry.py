#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import bz2
import sqlite3
import sys
import tempfile

if sys.version_info >= (3, 12):
    from importlib.resources import as_file, files
else:
    from importlib_resources import as_file, files

from pyowm.weatherapi30.location import Location

CITY_ID_DB_PATH = 'cityids/cities.db.bz2'


#!/usr/bin/env python
# -*- coding: utf-8 -*-

import os
import bz2
import sqlite3
import sys
import tempfile

if sys.version_info >= (3, 12):
    from importlib.resources import as_file, files
else:
    from importlib_resources import as_file, files

from pyowm.weatherapi30.location import Location
from pyowm.utils.geo import Point

CITY_ID_DB_PATH = 'cityids/cities.db.bz2'


class CityIDRegistry:
    MATCHINGS = {'exact':
        'SELECT city_id, name, country, state, lat, lon FROM city WHERE name=?'
        , 'like':
        'SELECT city_id, name, country, state, lat, lon FROM city WHERE name LIKE ?'
        }

    def __init__(self, sqlite_db_path: str):
        self._db_path = sqlite_db_path
        self._conn = None
        self.__decompress_db_to_memory(sqlite_db_path)

    @classmethod
    def get_instance(cls):
        """
        Factory method returning the default city ID registry
        :return: a `CityIDRegistry` instance
        """
        with as_file(files('pyowm').joinpath(CITY_ID_DB_PATH)) as db_path:
            return cls(str(db_path))

    def __decompress_db_to_memory(self, sqlite_db_path: str):
        """
        Decompresses to memory the SQLite database at the provided path
        :param sqlite_db_path: str
        :return: None
        """
        with bz2.open(sqlite_db_path, 'rb') as f:
            db_data = f.read()
        self._conn = sqlite3.connect(':memory:')
        self._conn.executescript(db_data.decode('utf-8'))

    def __query(self, sql_query: str, *args):
        """
        Queries the DB with the specified SQL query
        :param sql_query: str
        :return: list of tuples
        """
        cursor = self._conn.cursor()
        cursor.execute(sql_query, args)
        return cursor.fetchall()

    def ids_for(self, city_name, country=None, state=None, matching='like'):
        """
        Returns a list of tuples in the form (city_id, name, country, state, lat, lon )
        The rule for querying follows the provided `matching` parameter value.
        If `country` is provided, the search is restricted to the cities of
        the specified country, and an even stricter search when `state` is provided as well
        :param city_name: the string toponym of the city to search
        :param country: two character str representing the country where to
        search for the city. Defaults to `None`, which means: search in all
        countries.
        :param state: two character str representing the state where to
        search for the city. Defaults to `None`. When not `None` also `state` must be specified
        :param matching: str. Default is `like`. Possible values:
        `exact` - literal, case-sensitive matching
        `like` - matches cities whose name contains, as a substring, the string
        fed to the function, case-insensitive,
        :raises ValueError if the value for `matching` is unknown
        :return: list of tuples
        """
        if matching not in self.MATCHINGS:
            raise ValueError("Unknown matching type: %s" % matching)
        
        sql = self.MATCHINGS[matching]
        params = []
        
        if matching == 'exact':
            params.append(city_name)
        else:  # like
            params.append("%" + city_name + "%")
        
        if country:
            sql += " AND country=?"
            params.append(country)
        
        if state:
            sql += " AND state=?"
            params.append(state)
        
        return self.__query(sql, *params)

    def locations_for(self, city_name, country=None, state=None, matching=
        'like'):
        """
        Returns a list of `Location` objects
        The rule for querying follows the provided `matching` parameter value.
        If `country` is provided, the search is restricted to the cities of
        the specified country, and an even stricter search when `state` is provided as well
        :param city_name: the string toponym of the city to search
        :param country: two character str representing the country where to
        search for the city. Defaults to `None`, which means: search in all
        countries.
        :param state: two character str representing the state where to
        search for the city. Defaults to `None`. When not `None` also `state` must be specified
        :param matching: str. Default is `like`. Possible values:
        `exact` - literal, case-sensitive matching
        `like` - matches cities whose name contains, as a substring, the string
        fed to the function, case-insensitive,
        :raises ValueError if the value for `matching` is unknown
        :return: list of `Location` objects
        """
        results = self.ids_for(city_name, country, state, matching)
        return [Location(city_id, name, country, state, lat, lon) 
                for city_id, name, country, state, lat, lon in results]

    def geopoints_for(self, city_name, country=None, state=None, matching=
        'like'):
        """
        Returns a list of ``pyowm.utils.geo.Point`` objects corresponding to
        the int IDs and relative toponyms and 2-chars country of the cities
        matching the provided city name.
        The rule for identifying matchings is according to the provided
        `matching` parameter value.
        If `country` is provided, the search is restricted to the cities of
        the specified country.
        :param city_name: the string toponym of the city to search
        :param country: two character str representing the country where to
        search for the city. Defaults to `None`, which means: search in all
        countries.
        :param state: two character str representing the state where to
        search for the city. Defaults to `None`. When not `None` also `state` must be specified
        :param matching: str. Default is `nocase`. Possible values:
        `exact` - literal, case-sensitive matching
        `like` - matches cities whose name contains, as a substring, the string
        fed to the function, case-insensitive,
        :raises ValueError if the value for `matching` is unknown
        :return: list of `pyowm.utils.geo.Point` objects
        """
        results = self.ids_for(city_name, country, state, matching)
        return [Point(lon, lat) for _, _, _, _, lat, lon in results]
