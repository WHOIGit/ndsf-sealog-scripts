import json
import logging

from ._request import request
from .settings import (
    apiServerURL,
    apiServerFilePath,
    headers,
    eventAuxDataAPIPath,
)

dataSourceFilter = ["vehicleRealtimeFramegrabberData"]
imagePath = apiServerFilePath + "/images"


def getFramegrabListByLowering(lowering_uid):
    logging.debug("Exporting event data")
    query = "&data_source=".join(dataSourceFilter)

    framegrabFilenames = []

    try:
        url = (
            apiServerURL
            + eventAuxDataAPIPath
            + "/bylowering/"
            + lowering_uid
            + "?datasource="
            + query
        )
        logging.debug("URL: " + url)
        status, text = request(url, headers)

        if status != 404:
            framegrabs = json.loads(text)
            for data in framegrabs:
                for framegrab in data["data_array"]:
                    if framegrab["data_name"] == "filename":
                        framegrabFilenames.append(framegrab["data_value"])

    except Exception as error:
        logging.error(str(error))

    return framegrabFilenames


def getFramegrabListByCruise(cruise_uid):
    logging.debug("Exporting event data")
    query = "&data_source=".join(dataSourceFilter)

    framegrabFilenames = []

    try:
        url = (
            apiServerURL
            + eventAuxDataAPIPath
            + "/bycruise/"
            + cruise_uid
            + "?datasource="
            + query
        )
        logging.debug("URL: " + url)
        status, text = request(url, headers)

        if status != 404:
            framegrabs = json.loads(text)
            for data in framegrabs:
                for framegrab in data["data_array"]:
                    if framegrab["data_name"] == "filename":
                        framegrabFilenames.append(framegrab["data_value"])

    except Exception as error:
        logging.error(str(error))

    return framegrabFilenames


def getFramegrabListByFile(filename):

    logging.debug(filename)
    framegrabFilenames = []

    try:
        f = open(filename)
        r = json.loads(f.read())
        # logging.debug(r)

        for data in r:
            if data["data_source"] in dataSourceFilter:
                for framegrab in data["data_array"]:
                    if framegrab["data_name"] == "filename":
                        framegrabFilenames.append(framegrab["data_value"])

    except Exception as error:
        logging.error(str(error))

    return framegrabFilenames
