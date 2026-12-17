import json
import logging

from ._request import request
from .settings import apiServerURL, headers, eventTemplatesAPIPath


def getEventTemplates():

    try:
        url = apiServerURL + eventTemplatesAPIPath
        status, text = request(url, headers)

        if status != 404:
            eventTemplates = json.loads(text)
            logging.debug(json.dumps(eventTemplates))
            return eventTemplates

    except Exception as error:
        logging.debug(str(error))
        raise error
