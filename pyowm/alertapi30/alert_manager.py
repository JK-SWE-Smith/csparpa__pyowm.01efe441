#!/usr/bin/env python
# -*- coding: utf-8 -*-

from pyowm.alertapi30.alert import Alert
from pyowm.alertapi30.trigger import Trigger
from pyowm.alertapi30.uris import ROOT_ALERT_API_URL, TRIGGERS_URI, NAMED_TRIGGER_URI, ALERTS_URI, NAMED_ALERT_URI
from pyowm.commons.http_client import HttpClient
from pyowm.constants import ALERT_API_VERSION
from pyowm.utils import formatting, timestamps


class AlertManager:
    """
    A manager objects that provides a full interface to OWM Alert API. It implements CRUD methods on Trigger entities
    and read/deletion of related Alert objects

    :param API_key: the OWM Weather API key
    :type API_key: str
    :param config: the configuration dictionary
    :type config: dict
    :returns: an *AlertManager* instance
    :raises: *AssertionError* when no API Key is provided

    """

    def __init__(self, API_key, config):
        """TODO: Implement this function"""
        assert API_key is not None, "API Key must be provided"
        self._API_key = API_key
        self._config = config
        self._http_client = HttpClient(API_key, config)

    def alert_api_version(self):
        """TODO: Implement this function"""
        return ALERT_API_VERSION

    def create_trigger(self, start, end, conditions, area, alert_channels=None
        ):
        """
        Create a new trigger on the Alert API with the given parameters
        :param start: time object representing the time when the trigger begins to be checked
        :type start: int, ``datetime.datetime`` or ISO8601-formatted string
        :param end: time object representing the time when the trigger ends to be checked
        :type end: int, ``datetime.datetime`` or ISO8601-formatted string
        :param conditions: the `Condition` objects representing the set of checks to be done on weather variables
        :type conditions: list of `pyowm.utils.alertapi30.Condition` instances
        :param area: the geographic are over which conditions are checked: it can be composed by multiple geoJSON types
        :type area: list of geoJSON types
        :param alert_channels: the alert channels through which alerts originating from this `Trigger` can be consumed.
        Defaults to OWM API polling
        :type alert_channels: list of `pyowm.utils.alertapi30.AlertChannel` instances
        :returns:  a *Trigger* instance
        :raises: *ValueError* when start or end epochs are `None` or when end precedes start or when conditions or area
        are empty collections
        """
        """TODO: Implement this function"""
        # Validate inputs
        if start is None or end is None:
            raise ValueError("Start and end must not be None")
        
        # Convert start and end to timestamps if needed
        if hasattr(start, 'timestamp'):
            start = int(start.timestamp())
        elif isinstance(start, str):
            start = timestamps.to_UNIXtime(start)
            
        if hasattr(end, 'timestamp'):
            end = int(end.timestamp())
        elif isinstance(end, str):
            end = timestamps.to_UNIXtime(end)
        
        if end < start:
            raise ValueError("End must not precede start")
        
        if not conditions or len(conditions) == 0:
            raise ValueError("Conditions must not be empty")
        
        if not area or len(area) == 0:
            raise ValueError("Area must not be empty")
        
        # Build the trigger data
        trigger_data = {
            "start": start,
            "end": end,
            "conditions": [c.to_dict() for c in conditions],
            "area": area
        }
        
        if alert_channels:
            trigger_data["alert_channels"] = [ac.to_dict() for ac in alert_channels]
        
        # Make the API request
        json_data = self._http_client.post(ROOT_ALERT_API_URL + TRIGGERS_URI, trigger_data)
        
        return Trigger.from_dict(json_data)

    def get_triggers(self):
        """
        Retrieves all of the user's triggers that are set on the Weather Alert API.

        :returns: list of `pyowm.alertapi30.trigger.Trigger` objects

        """
        """TODO: Implement this function"""
        json_data = self._http_client.get(ROOT_ALERT_API_URL + TRIGGERS_URI)
        return [Trigger.from_dict(item) for item in json_data]

    def get_trigger(self, trigger_id):
        """
        Retrieves the named trigger from the Weather Alert API.

        :param trigger_id: the ID of the trigger
        :type trigger_id: str
        :return: a `pyowm.alertapi30.trigger.Trigger` instance
        """
        """TODO: Implement this function"""
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return Trigger.from_dict(json_data)

    def update_trigger(self, trigger):
        """
        Updates on the Alert API the trigger record having the ID of the specified Trigger object: the remote record is
        updated with data from the local Trigger object.

        :param trigger: the Trigger with updated data
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: ``None`` if update is successful, an error otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        self._http_client.put(ROOT_ALERT_API_URL + uri, trigger.to_dict())

    def delete_trigger(self, trigger):
        """
        Deletes from the Alert API the trigger record identified by the ID of the provided
        `pyowm.alertapi30.trigger.Trigger`, along with all related alerts

        :param trigger: the `pyowm.alertapi30.trigger.Trigger` object to be deleted
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :returns: `None` if deletion is successful, an exception otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def get_alerts_for(self, trigger):
        """
        Retrieves all of the alerts that were fired for the specified Trigger
        :param trigger: the trigger
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: list of `pyowm.alertapi30.alert.Alert` objects
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + ALERTS_URI
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return [Alert.from_dict(item) for item in json_data]

    def get_alert(self, alert_id, trigger):
        """
        Retrieves info about the alert record on the Alert API that has the specified ID and belongs to the specified
        parent Trigger object
        :param trigger: the parent trigger
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :param alert_id: the ID of the alert
        :type alert_id `pyowm.alertapi30.alert.Alert`
        :return: an `pyowm.alertapi30.alert.Alert` instance
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + NAMED_ALERT_URI.format(alert_id=alert_id)
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return Alert.from_dict(json_data)

    def delete_all_alerts_for(self, trigger):
        """
        Deletes all of the alert that were fired for the specified Trigger
        :param trigger: the trigger whose alerts are to be cleared
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: `None` if deletion is successful, an exception otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + ALERTS_URI
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def delete_alert(self, alert):
        """
        Deletes the specified alert from the Alert API
        :param alert: the alert to be deleted
        :type alert: pyowm.alertapi30.alert.Alert`
        :return: ``None`` if the deletion was successful, an error otherwise
        """
        """TODO: Implement this function"""
        # Need to get the trigger from the alert to build the URI
        trigger_id = alert.get_trigger_id()
        alert_id = alert.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + NAMED_ALERT_URI.format(alert_id=alert_id)
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def __repr__(self):
        """TODO: Implement this function"""
        return "<AlertManager>"


class AlertManager:
    """
    A manager objects that provides a full interface to OWM Alert API. It implements CRUD methods on Trigger entities
    and read/deletion of related Alert objects

    :param API_key: the OWM Weather API key
    :type API_key: str
    :param config: the configuration dictionary
    :type config: dict
    :returns: an *AlertManager* instance
    :raises: *AssertionError* when no API Key is provided

    """

    def __init__(self, API_key, config):
        """TODO: Implement this function"""
        assert API_key is not None, "API Key must be provided"
        self._API_key = API_key
        self._config = config
        self._http_client = HttpClient(API_key, config)

    def alert_api_version(self):
        """TODO: Implement this function"""
        return ALERT_API_VERSION

    def create_trigger(self, start, end, conditions, area, alert_channels=None
        ):
        """
        Create a new trigger on the Alert API with the given parameters
        :param start: time object representing the time when the trigger begins to be checked
        :type start: int, ``datetime.datetime`` or ISO8601-formatted string
        :param end: time object representing the time when the trigger ends to be checked
        :type end: int, ``datetime.datetime`` or ISO8601-formatted string
        :param conditions: the `Condition` objects representing the set of checks to be done on weather variables
        :type conditions: list of `pyowm.utils.alertapi30.Condition` instances
        :param area: the geographic are over which conditions are checked: it can be composed by multiple geoJSON types
        :type area: list of geoJSON types
        :param alert_channels: the alert channels through which alerts originating from this `Trigger` can be consumed.
        Defaults to OWM API polling
        :type alert_channels: list of `pyowm.utils.alertapi30.AlertChannel` instances
        :returns:  a *Trigger* instance
        :raises: *ValueError* when start or end epochs are `None` or when end precedes start or when conditions or area
        are empty collections
        """
        """TODO: Implement this function"""
        # Validate inputs
        if start is None or end is None:
            raise ValueError("Start and end must not be None")
        
        # Convert start and end to timestamps if needed
        if hasattr(start, 'timestamp'):
            start = int(start.timestamp())
        elif isinstance(start, str):
            start = timestamps.to_UNIXtime(start)
            
        if hasattr(end, 'timestamp'):
            end = int(end.timestamp())
        elif isinstance(end, str):
            end = timestamps.to_UNIXtime(end)
        
        if end < start:
            raise ValueError("End must not precede start")
        
        if not conditions or len(conditions) == 0:
            raise ValueError("Conditions must not be empty")
        
        if not area or len(area) == 0:
            raise ValueError("Area must not be empty")
        
        # Build the trigger data
        trigger_data = {
            "start": start,
            "end": end,
            "conditions": [c.to_dict() for c in conditions],
            "area": area
        }
        
        if alert_channels:
            trigger_data["alert_channels"] = [ac.to_dict() for ac in alert_channels]
        
        # Make the API request
        json_data = self._http_client.post(ROOT_ALERT_API_URL + TRIGGERS_URI, trigger_data)
        
        return Trigger.from_dict(json_data)

    def get_triggers(self):
        """
        Retrieves all of the user's triggers that are set on the Weather Alert API.

        :returns: list of `pyowm.alertapi30.trigger.Trigger` objects

        """
        """TODO: Implement this function"""
        json_data = self._http_client.get(ROOT_ALERT_API_URL + TRIGGERS_URI)
        return [Trigger.from_dict(item) for item in json_data]

    def get_trigger(self, trigger_id):
        """
        Retrieves the named trigger from the Weather Alert API.

        :param trigger_id: the ID of the trigger
        :type trigger_id: str
        :return: a `pyowm.alertapi30.trigger.Trigger` instance
        """
        """TODO: Implement this function"""
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return Trigger.from_dict(json_data)

    def update_trigger(self, trigger):
        """
        Updates on the Alert API the trigger record having the ID of the specified Trigger object: the remote record is
        updated with data from the local Trigger object.

        :param trigger: the Trigger with updated data
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: ``None`` if update is successful, an error otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        self._http_client.put(ROOT_ALERT_API_URL + uri, trigger.to_dict())

    def delete_trigger(self, trigger):
        """
        Deletes from the Alert API the trigger record identified by the ID of the provided
        `pyowm.alertapi30.trigger.Trigger`, along with all related alerts

        :param trigger: the `pyowm.alertapi30.trigger.Trigger` object to be deleted
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :returns: `None` if deletion is successful, an exception otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id)
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def get_alerts_for(self, trigger):
        """
        Retrieves all of the alerts that were fired for the specified Trigger
        :param trigger: the trigger
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: list of `pyowm.alertapi30.alert.Alert` objects
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + ALERTS_URI
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return [Alert.from_dict(item) for item in json_data]

    def get_alert(self, alert_id, trigger):
        """
        Retrieves info about the alert record on the Alert API that has the specified ID and belongs to the specified
        parent Trigger object
        :param trigger: the parent trigger
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :param alert_id: the ID of the alert
        :type alert_id `pyowm.alertapi30.alert.Alert`
        :return: an `pyowm.alertapi30.alert.Alert` instance
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + NAMED_ALERT_URI.format(alert_id=alert_id)
        json_data = self._http_client.get(ROOT_ALERT_API_URL + uri)
        return Alert.from_dict(json_data)

    def delete_all_alerts_for(self, trigger):
        """
        Deletes all of the alert that were fired for the specified Trigger
        :param trigger: the trigger whose alerts are to be cleared
        :type trigger: `pyowm.alertapi30.trigger.Trigger`
        :return: `None` if deletion is successful, an exception otherwise
        """
        """TODO: Implement this function"""
        trigger_id = trigger.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + ALERTS_URI
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def delete_alert(self, alert):
        """
        Deletes the specified alert from the Alert API
        :param alert: the alert to be deleted
        :type alert: pyowm.alertapi30.alert.Alert`
        :return: ``None`` if the deletion was successful, an error otherwise
        """
        """TODO: Implement this function"""
        # Need to get the trigger from the alert to build the URI
        trigger_id = alert.get_trigger_id()
        alert_id = alert.get_id()
        uri = NAMED_TRIGGER_URI.format(trigger_id=trigger_id) + NAMED_ALERT_URI.format(alert_id=alert_id)
        self._http_client.delete(ROOT_ALERT_API_URL + uri)

    def __repr__(self):
        """TODO: Implement this function"""
        return "<AlertManager>"