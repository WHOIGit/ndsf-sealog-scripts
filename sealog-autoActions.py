#!/usr/bin/env python3
'''
This service listens for new events submitted to Sealog and performs additional 
actions depending on the recieved event.

This service listens for 'Off deck' and 'On deck' milestones and enables/
disables the ASNAP functionality and if a lowering is currently active it will
set the start/stop time to the time of the event.

This service listens for 'On bottom' and 'Off bottom' milestones and if a 
lowering is currently active it will set the lowering_on/off_bottom milestone 
time to the time of the event.
'''

import asyncio
import logging

import sealog


logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__file__)


ASNAP_STATUS_VAR_NAME = 'asnapStatus'
ASNAP_STATUS_VAR_ID = None

CLIENT_WSID = 'autoActions'
CLIENT = sealog.Client.from_env()

AUX_DATA_TEMPLATE = {
    'event_id': None,
    'data_source': None,
    'data_array': [],
}


def init_asnap_status_var_id():
    global ASNAP_STATUS_VAR_ID
    var = CLIENT.get_custom_var(ASNAP_STATUS_VAR_NAME)
    ASNAP_STATUS_VAR_ID = var['id'] if var else None
    logging.info(f'Got asnapStatus variable ID: {ASNAP_STATUS_VAR_ID}') 


def enable_asnap():
    logger.info('Turning ASNAP on')
    CLIENT.set_custom_var(ASNAP_STATUS_VAR_ID, 'On')

def disable_asnap():
    logger.info('Turning ASNAP off')
    CLIENT.set_custom_var(ASNAP_STATUS_VAR_ID, 'Off')


def stamp_lowering_milestone(milestone, event):
    lowering = CLIENT.get_lowering_by_event(event['message']['id'])
    if not lowering:
        logger.warning('Cannot stamp lowering record because there is no '
                       'active lowering')
        return
    
    logger.info(f'Setting {milestone} time for lowering '
                f'{lowering["lowering_id"]} to {event["message"]["ts"]}')

    if milestone in ('start', 'stop'):
        payload = {
            f'{milestone}_ts': event['message']['ts']
        }
    elif milestone in ('on_bottom', 'off_bottom'):
        payload = {
            'lowering_additional_meta': lowering['lowering_additional_meta'],
        }
        payload['lowering_additional_meta'].setdefault('milestones', {})\
               [f'lowering_{milestone}'] = event['message']['ts']
        del payload['lowering_additional_meta']['lowering_files']
    else:
        raise ValueError('Unexpected milestone')

    CLIENT.update_lowering(lowering['lowering_id'], payload)


async def handle_event(event):
    if event['message']['event_value'] != 'VEHICLE':
        return

    for option in event['message']['event_options']:
        option_name_val = (option['event_option_name'],
                           option['event_option_value'])
        
        if option_name_val == ('milestone', 'Alvin off deck'):
            stamp_lowering_milestone('start', event)

        elif option_name_val == ('milestone', 'On bottom'):
            enable_asnap()
            stamp_lowering_milestone('on_bottom', event)
        
        elif option_name_val == ('milestone', 'Off bottom'):
            disable_asnap()
            stamp_lowering_milestone('off_bottom', event)
        
        elif option_name_val == ('milestone', 'Alvin on deck'):
            stamp_lowering_milestone('stop', event)


if __name__ == '__main__':
    try:
        init_asnap_status_var_id()
    except:
        logger.exception('Could not resolve asnapStatus variable ID')
        quit()

    asyncio.run(CLIENT.listen(
        CLIENT_WSID,
        ['/ws/status/newEvents', '/ws/status/updateEvents'],
        handle_event,
    ))
