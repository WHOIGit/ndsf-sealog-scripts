import json
import logging

from ._request import request
from .settings import apiServerURL, headers, eventExportsAPIPath


def getEventExport(event_uid):

    try:
        url = apiServerURL + eventExportsAPIPath + "/" + event_uid
        status, text = request(url, headers)

        if status != 404:
            event = json.loads(text)
            logging.debug(json.dumps(event))
            return event

    except Exception as error:
        logging.debug(str(error))
        raise error


def getEventExportsByCruise(cruise_uid, export_format="json", filter=""):

    try:
        url = (
            apiServerURL
            + eventExportsAPIPath
            + "/bycruise/"
            + cruise_uid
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

    except Exception as error:
        logging.debug(str(error))
        raise error


def getEventExportsByLowering(lowering_uid, export_format="json", filter=""):

    try:
        url = (
            apiServerURL
            + eventExportsAPIPath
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

    except Exception as error:
        logging.debug(str(error))
        raise error
