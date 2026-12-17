import json
import logging

from ._request import request
from .settings import apiServerURL, headers, eventsAPIPath


def getEvent(event_uid):

    try:
        url = apiServerURL + eventsAPIPath + "/" + event_uid
        status, text = request(url, headers)

        if status != 404:
            event = json.loads(text)
            logging.debug(json.dumps(event))
            return event

    except Exception as error:
        logging.debug(str(error))
        raise error


def getEventsByCruise(cruise_uid, export_format="json", filter=""):

    if filter != "":
        url += "&value=" + filter

    try:
        url = (
            apiServerURL
            + eventsAPIPath
            + "/bycruise/"
            + cruise_uid
            + "?format="
            + export_format
        )
        status, text = request(url, headers)

        if status != 404:

            if export_format == "json":
                events = json.loads(text)
                return events

            return text

        if export_format == "json":
            events = json.loads("[]")
            return events

    except Exception as error:
        logging.debug(str(error))
        raise error


def getEventsByLowering(lowering_uid, export_format="json", filter=""):

    try:
        url = (
            apiServerURL
            + eventsAPIPath
            + "/bylowering/"
            + lowering_uid
            + "?format="
            + export_format
        )

        if filter != "":
            url += "&value=" + filter

        status, text = request(url, headers)

        if status != 404:

            if export_format == "json":
                events = json.loads(text)
                return events

            return text

        if export_format == "json":
            events = json.loads("[]")
            return events

    except Exception as error:
        logging.debug(str(error))
        raise error
