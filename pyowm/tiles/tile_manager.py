#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.commons.enums import ImageTypeEnum
from pyowm.commons.http_client import HttpClient
from pyowm.commons.image import Image
from pyowm.commons.tile import Tile
from pyowm.tiles.uris import ROOT_TILE_URL, NAMED_MAP_LAYER_URL


class TileManager:
    """
    A manager objects that reads OWM map layers tile images .

    :param API_key: the OWM Weather API key
    :type API_key: str
    :param map_layer: the layer for which you want tiles fetched. Allowed map layers are specified by
        the `pyowm.tiles.enum.MapLayerEnum` enumerator class.
    :type map_layer: str
    :param config: the configuration dictionary
    :type config: dict
    :returns: a *TileManager* instance
    :raises: *AssertionError* when no API Key or no map layer is provided, or map layer name is not a string

    """

    def __init__(self, API_key, map_layer, config):
        """TODO: Implement this function"""
        assert API_key is not None, "API key must be provided"
        assert map_layer is not None, "Map layer must be provided"
        assert isinstance(map_layer, str), "Map layer name must be a string"
        
        self.API_key = API_key
        self.map_layer = map_layer
        self.config = config
        self.http_client = HttpClient(config)

    def get_tile(self, x, y, zoom):
        """
        Retrieves the tile having the specified coordinates and zoom level

        :param x: horizontal tile number in OWM tile reference system
        :type x: int
        :param y: vertical tile number in OWM tile reference system
        :type y: int
        :param zoom: zoom level for the tile
        :type zoom: int
        :returns: a `pyowm.tiles.Tile` instance

        """
        """TODO: Implement this function"""
        # Build the URL for the tile request
        url = NAMED_MAP_LAYER_URL.format(
            map_layer=self.map_layer,
            x=x,
            y=y,
            zoom=zoom
        )
        
        # Make the HTTP request to get the tile image
        response = self.http_client.get(url, params={'appid': self.API_key})
        
        # Create and return a Tile object with the image data
        image = Image(response.content, ImageTypeEnum.PNG)
        return Tile(x, y, zoom, image)

    def __repr__(self):
        """TODO: Implement this function"""
        return "<TileManager: API_key={0}, map_layer={1}>".format(self.API_key, self.map_layer)
