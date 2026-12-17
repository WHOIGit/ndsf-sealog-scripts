import json
import logging

from ._request import request
from .settings import apiServerURL, headers, loweringsAPIPath


def getLoweringUIDByID(lowering_id):

    text = ""
    try:
        url = apiServerURL + loweringsAPIPath
        _, text = request(url, headers, allow_404=False)

        lowerings = json.loads(text)
        for lowering in lowerings:
            if lowering["lowering_id"] == lowering_id:
                logging.debug(json.dumps(lowering))
                return lowering["id"]
    except Exception as error:
        logging.error(text or error)
        logging.debug(str(error))
        raise error


def getLowerings():

    try:
        url = apiServerURL + loweringsAPIPath
        status, text = request(url, headers)

        if status != 404:
            lowerings = json.loads(text)
            return lowerings

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLoweringUIDsByCruise(cruise_uid):

    try:
        url = apiServerURL + loweringsAPIPath + "/bycruise/" + cruise_uid
        status, text = request(url, headers)

        if status != 404:
            lowerings = json.loads(text)
            logging.debug(json.dumps(lowerings))
            return (lowering["id"] for lowering in lowerings)

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLoweringIDsByCruise(cruise_uid):

    try:
        url = apiServerURL + loweringsAPIPath + "/bycruise/" + cruise_uid
        status, text = request(url, headers)

        if status != 404:
            lowerings = json.loads(text)
            logging.debug(json.dumps(lowerings))
            return (lowering["lowering_id"] for lowering in lowerings)

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLowering(lowering_uid):

    try:
        url = apiServerURL + loweringsAPIPath + "/" + lowering_uid
        status, text = request(url, headers)

        if status != 404:
            lowering = json.loads(text)
            logging.debug(json.dumps(lowering))
            return lowering

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLoweringByID(lowering_id):

    try:
        url = apiServerURL + loweringsAPIPath
        status, text = request(url, headers)

        if status != 404:
            lowerings = json.loads(text)
            for lowering in lowerings:
                if lowering["lowering_id"] == lowering_id:
                    logging.debug(json.dumps(lowering))
                    return lowering

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLoweringsByCruise(cruise_uid):

    try:
        url = apiServerURL + loweringsAPIPath + "/bycruise/" + cruise_uid
        status, text = request(url, headers)

        if status != 404:
            lowerings = json.loads(text)
            logging.debug(json.dumps(lowerings))
            return lowerings

    except Exception as error:
        logging.debug(str(error))
        raise error


def getLoweringByEvent(event_uid):

    try:
        url = apiServerURL + loweringsAPIPath + "/byevent/" + event_uid
        status, text = request(url, headers)

        if status != 404:
            lowering = json.loads(text)
            logging.debug(json.dumps(lowering))
            return lowering

    except Exception as error:
        logging.debug(str(error))
        raise error
