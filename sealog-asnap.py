#!/usr/bin/env python3
'''
This service submits ASNAP events to Sealog at the specified interval so long
as Sealog says ASNAPs be created.
'''

import argparse
import logging
import time

import sealog


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__file__)


ASNAP_STATUS_VAR_NAME = 'asnapStatus'

EVENT_TEMPLATE = {
    'event_value': 'ASNAP',
    'event_options': [],
    'event_free_text': '',
}


CLIENT = sealog.Client.from_env()


def is_asnap_enabled():
    var = CLIENT.get_custom_var(ASNAP_STATUS_VAR_NAME)
    return var is not None and var['custom_var_value'] == 'On'


def post_asnap_event():
    CLIENT.create_event(EVENT_TEMPLATE)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('-i', '--interval', type=int, default=10,
                        help='ASNAP interval in seconds')
    args = parser.parse_args()

    while True:
        try:
            if is_asnap_enabled():
                post_asnap_event()
        except KeyboardInterrupt:
            quit()
        except:
            logger.exception('An error occurred while performing ASNAP')
        finally:
            time.sleep(args.interval)
