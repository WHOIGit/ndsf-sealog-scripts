import json
import logging

from ._request import request
from .settings import apiServerURL, headers, cruisesAPIPath, loweringsAPIPath


def getCruise(cruise_uid):

    try:
        url = apiServerURL + cruisesAPIPath + "/" + cruise_uid
        status, text = request(url, headers)

        if status != 404:
            cruise = json.loads(text)
            logging.debug(json.dumps(cruise))
            return cruise

    except Exception as error:
        logging.error(str(error))
        raise error


def getCruises():

    try:
        url = apiServerURL + cruisesAPIPath
        status, text = request(url, headers)

        if status != 404:
            cruises = json.loads(text)
            return cruises

    except Exception as error:
        logging.error(str(error))
        raise error


def getCruiseUIDByID(cruise_id):

    try:
        url = apiServerURL + cruisesAPIPath
        status, text = request(url, headers)

        if status != 404:
            cruises = json.loads(text)
            for cruise in cruises:
                if cruise["cruise_id"] == cruise_id:
                    logging.debug(json.dumps(cruise))
                    return cruise["id"]

    except Exception as error:
        logging.error(str(error))
        raise error


def getCruiseByID(cruise_id):

    try:
        url = apiServerURL + cruisesAPIPath
        status, text = request(url, headers)

        if status != 404:
            cruises = json.loads(text)
            for cruise in cruises:
                if cruise["cruise_id"] == cruise_id:
                    logging.debug(json.dumps(cruise))
                    return cruise

    except Exception as error:
        logging.error(str(error))
        raise error


def getCruiseByLowering(lowering_uid):

    text = ""
    try:
        url = apiServerURL + cruisesAPIPath + "/bylowering/" + lowering_uid
        status, text = request(url, headers)

        if status != 404:
            cruise = json.loads(text)
            logging.debug(json.dumps(cruise))
            return cruise

    except Exception as error:
        logging.error(text or error)
        logging.debug(str(error))
        raise error


def getCruiseByEvent(event_uid):

    text = ""
    try:
        url = apiServerURL + cruisesAPIPath + "/byevent/" + event_uid
        status, text = request(url, headers)

        if status != 404:
            cruise = json.loads(text)
            logging.debug(json.dumps(cruise))
            return cruise

    except Exception as error:
        logging.error(text or error)
        logging.debug(str(error))
        raise error
