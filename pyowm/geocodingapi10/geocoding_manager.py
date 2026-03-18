from pyowm.commons.http_client import HttpClient
from pyowm.commons.uris import ROOT_GEOCODING_API_URL, DIRECT_GEOCODING_URI, REVERSE_GEOCODING_URI
from pyowm.constants import GEOCODING_API_VERSION
from pyowm.utils import geo
from pyowm.weatherapi30.location import Location


from pyowm.commons.http_client import HttpClient
from pyowm.commons.uris import ROOT_GEOCODING_API_URL, DIRECT_GEOCODING_URI, REVERSE_GEOCODING_URI
from pyowm.constants import GEOCODING_API_VERSION
from pyowm.utils import geo
from pyowm.weatherapi30.location import Location


class GeocodingManager:
    """
    A manager objects that provides a full interface to OWM Geocoding API.

    :param API_key: the OWM API key
    :type API_key: str
    :param config: the configuration dictionary
    :type config: dict
    :returns: an *GeocodingManager* instance
    :raises: *AssertionError* when no API Key is provided

    """

    def __init__(self, API_key, config):
        """TODO: Implement this function"""
        assert API_key is not None, "API key is required"
        self._API_key = API_key
        self._config = config
        self._http_client = HttpClient(config)

    def geocoding_api_version(self):
        """TODO: Implement this function"""
        return GEOCODING_API_VERSION

    def geocode(self, toponym, country=None, state_code=None, limit=None):
        """
        Invokes the direct geocoding API endpoint

        :param toponym: the name of the location
        :type toponym: `str`
        :param country: the 2-chars ISO symbol of the country
        :type country: `str` or `None`
        :param state_code: the 2-chars ISO symbol of state (only useful in case the country is US)
        :type state_code: `str` or `None`
        :param limit: the max number of results to be returned in case of multiple matchings (no limits by default)
        :type limit: `int` or `None`
        :returns: a list of *Location* instances
        :raises: *AssertionError*, *ValueError*, *APIRequestError*

        """
        """TODO: Implement this function"""
        assert toponym is not None, "Toponym must be provided"
        
        # Build query parameters
        params = {"q": toponym}
        if country:
            params["country"] = country
        if state_code:
            params["state"] = state_code
        if limit:
            params["limit"] = limit
        
        # Build the URL
        url = ROOT_GEOCODING_API_URL + DIRECT_GEOCODING_URI
        url = url.format(self._API_key)
        
        # Make the request
        _, json_data = self._http_client.get(url, params=params)
        
        # Parse response into Location objects
        return [geo.parse_geo_response(item) for item in json_data]

    def reverse_geocode(self, lat, lon, limit=None):
        """TODO: Implement this function"""
        assert lat is not None and lon is not None, "Latitude and longitude must be provided"
        
        # Build query parameters
        params = {"lat": lat, "lon": lon}
        if limit:
            params["limit"] = limit
        
        # Build the URL
        url = ROOT_GEOCODING_API_URL + REVERSE_GEOCODING_URI
        url = url.format(self._API_key)
        
        # Make the request
        _, json_data = self._http_client.get(url, params=params)
        
        # Parse response into Location objects
        return [geo.parse_geo_response(item) for item in json_data]

    def __repr__(self):
        """TODO: Implement this function"""
        return "<GeocodingManager - API key: %s>" % self._API_key