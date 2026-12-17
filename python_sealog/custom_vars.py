import json
import logging

from ._request import request
from .settings import apiServerURL, headers, customVarAPIPath


def getCustomVar(var_uid):

    try:
        url = apiServerURL + customVarAPIPath + "/" + var_uid
        status, text = request(url, headers)
        logging.debug(text)

        if status != 404:
            customVar = json.loads(text)
            logging.debug(json.dumps(customVar))
            return customVar

    except Exception as error:
        logging.error("Error retrieving custom variable ID")
        logging.debug(str(error))
        raise error


def getCustomVarUIDByName(var_name):

    try:
        url = apiServerURL + customVarAPIPath
        status, text = request(url, headers)
        logging.debug(text)

        if status != 404:
            customVars = json.loads(text)
            for customVar in customVars:
                if customVar["custom_var_name"] == var_name:
                    return customVar["id"]

    except Exception as error:
        logging.error("Error retrieving custom variable ID")
        logging.debug(str(error))
        raise error


def setCustomVar(var_uid, value):

    try:
        payload = {"custom_var_value": value}
        _, text = request(
            apiServerURL + customVarAPIPath + "/" + var_uid,
            headers,
            method="PATCH",
            data=payload,
            allow_404=False,
        )
        logging.debug(text)

    except Exception as error:
        logging.error("Error updating custom variable ID")
        logging.debug(str(error))
        raise error
