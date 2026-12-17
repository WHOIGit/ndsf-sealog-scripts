import json
import logging

from ._request import request
from .settings import apiServerURL, headers, eventAuxDataAPIPath


def getEventAuxDataByCruise(cruise_uid, datasource=""):

    try:
        url = apiServerURL + eventAuxDataAPIPath + "/bycruise/" + cruise_uid

        if datasource != "":
            url += "&datasource=" + datasource

        status, text = request(url, headers)

        if status != 404:
            eventAuxData = json.loads(text)
            logging.debug(json.dumps(eventAuxData))
            return eventAuxData

    except Exception as error:
        logging.debug(str(error))
        raise error


def getEventAuxDataByLowering(lowering_uid, datasource=""):

    try:
        url = apiServerURL + eventAuxDataAPIPath + "/bylowering/" + lowering_uid

        if datasource != "":
            url += "&datasource=" + datasource

        _, text = request(url, headers, allow_404=False)

        eventAuxData = json.loads(text)
        logging.debug(json.dumps(eventAuxData))
        return eventAuxData

    except Exception as error:
        logging.debug(str(error))
        raise error
