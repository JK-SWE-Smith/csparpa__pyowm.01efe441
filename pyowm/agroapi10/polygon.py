#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.utils.geo import GeometryBuilder
from pyowm.utils.geo import Point as GeoPoint
from pyowm.utils.geo import Polygon as GeoPolygon


class Polygon:
    """
    A Polygon feature, foundational element for all Agro API operations

    :param id: the polygon's ID
    :type id: str
    :param name: the polygon's name
    :type namr: str
    :param geopolygon: the `pyowm.utils.geo.Polygon` instance that represents this polygon
    :type geopolygon: `pyowm.utils.geo.Polygon`
    :param center: the `pyowm.utils.geo.Point` instance that represents the central point of the polygon
    :type center: `pyowm.utils.geo.Point`
    :param area: the area of the polygon in hectares
    :type area: float or int
    :param user_id: the ID of the user owning this polygon
    :type user_id: str
    :returns: a `Polygon` instance
    :raises: `AssertionError` when either id is `None` or geopolygon, center or area have wrong type
    """

    def __init__(self, id, name=None, geopolygon=None, center=None, area=None, user_id=None):
        """TODO: Implement this function"""
        # Assert id is not None
        assert id is not None, "id cannot be None"
        
        # Assert geopolygon, center, area have correct types if provided
        if geopolygon is not None:
            assert isinstance(geopolygon, GeoPolygon), "geopolygon must be a GeoPolygon instance"
        if center is not None:
            assert isinstance(center, GeoPoint), "center must be a GeoPoint instance"
        if area is not None:
            assert isinstance(area, (int, float)), "area must be a float or int"
        
        self.id = id
        self.name = name
        self.geopolygon = geopolygon
        self.center = center
        self.area = area
        self.user_id = user_id

    @property
    def area_km(self):
        """TODO: Implement this function"""
        if self.area is None:
            return None
        return self.area * 0.01

    @classmethod
    def from_dict(cls, the_dict):
        """TODO: Implement this function"""
        if the_dict is None:
            return None
        
        id = the_dict.get('id', None)
        name = the_dict.get('name', None)
        geopolygon = the_dict.get('geopolygon', None)
        center = the_dict.get('center', None)
        area = the_dict.get('area', None)
        user_id = the_dict.get('user_id', None)
        
        return cls(id=id, name=name, geopolygon=geopolygon, center=center, area=area, user_id=user_id)

    def __repr__(self):
        """TODO: Implement this function"""
        return "Polygon(id={!r}, name={!r}, geopolygon={!r}, center={!r}, area={!r}, user_id={!r})".format(
            self.id, self.name, self.geopolygon, self.center, self.area, self.user_id
        )
