'''Minimal Sealog HTTP and WebSocket client built on the standard library.'''

from collections.abc import Awaitable, Callable, Sequence
import json
import logging
import os
from typing import Any
import urllib.error
import urllib.parse
import urllib.request

DEFAULT_API_URL = 'http://localhost:8000/sealog-server'
DEFAULT_WS_URL = 'ws://localhost:8000/ws'
DEFAULT_TIMEOUT = 30.0

logger = logging.getLogger(__name__)


def _quote(segment: str) -> str:
    return urllib.parse.quote(segment, safe='')


class Client:
    '''Client for the Sealog v1 REST API and @hapi/nes WebSocket stream.'''

    def __init__(
        self,
        api_url: str = DEFAULT_API_URL,
        token: str = '',
        ws_url: str | None = DEFAULT_WS_URL,
        timeout: float | None = DEFAULT_TIMEOUT,
    ) -> None:
        self.api_url = api_url.rstrip('/')
        self.token = token
        self.ws_url = ws_url
        self.timeout = timeout

    @classmethod
    def from_env(
        cls,
        *,
        api_url: str | None = None,
        token: str | None = None,
        ws_url: str | None = None,
        timeout: float | None = DEFAULT_TIMEOUT,
    ) -> 'Client':
        return cls(
            api_url=(
                os.environ.get('SEALOG_API_URL') or DEFAULT_API_URL
                if api_url is None else api_url
            ),
            token=(
                os.environ.get('SEALOG_TOKEN', '')
                if token is None else token
            ),
            ws_url=(
                os.environ.get('SEALOG_WS_URL') or DEFAULT_WS_URL
                if ws_url is None else ws_url
            ),
            timeout=timeout,
        )

    @property
    def headers(self) -> dict[str, str]:
        return {'authorization': self.token}

    def request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: Any = None,
        allow_404: bool = False,
    ) -> Any:
        url = f'{self.api_url}{path}'
        if params:
            url = f'{url}?{urllib.parse.urlencode(params)}'

        req_headers = self.headers
        data = None
        if json_body is not None:
            req_headers['Content-Type'] = 'application/json'
            data = json.dumps(json_body).encode()

        req = urllib.request.Request(
            url, data=data, headers=req_headers, method=method,
        )
        urlopen_kwargs: dict[str, Any] = {}
        if self.timeout is not None:
            urlopen_kwargs['timeout'] = self.timeout

        try:
            with urllib.request.urlopen(req, **urlopen_kwargs) as response:
                logger.debug('%s %s -> %s', method, url, response.status)
                raw = response.read()
        except urllib.error.HTTPError as e:
            if allow_404 and e.code == 404:
                with e:
                    e.read()
                logger.debug('%s %s -> 404', method, url)
                return None
            raise

        if not raw:
            return None
        return json.loads(raw.decode())

    def get_custom_var(self, name: str) -> dict[str, Any] | None:
        results = self.request(
            'GET', '/api/v1/custom_vars', params={'name': name}, allow_404=True,
        )
        return results[0] if results else None

    def set_custom_var(self, var_id: str, value: str) -> Any:
        return self.request(
            'PATCH',
            f'/api/v1/custom_vars/{_quote(var_id)}',
            json_body={'custom_var_value': value},
        )

    def get_cruises(self) -> list[dict[str, Any]]:
        return self.request('GET', '/api/v1/cruises', allow_404=True) or []

    def get_cruise_by_lowering(self, lowering_id: str) -> dict[str, Any] | None:
        return self.request(
            'GET', f'/api/v1/cruises/bylowering/{_quote(lowering_id)}',
            allow_404=True,
        )

    def get_lowerings(
        self, *, lowering_id: str | None = None,
    ) -> list[dict[str, Any]]:
        params = {'lowering_id': lowering_id} if lowering_id is not None else None
        return self.request(
            'GET', '/api/v1/lowerings', params=params, allow_404=True,
        ) or []

    def get_lowering_by_event(self, event_id: str) -> dict[str, Any] | None:
        return self.request(
            'GET', f'/api/v1/lowerings/byevent/{_quote(event_id)}',
            allow_404=True,
        )

    def update_lowering(self, lowering_id: str, payload: dict[str, Any]) -> Any:
        return self.request(
            'PATCH',
            f'/api/v1/lowerings/{_quote(lowering_id)}',
            json_body=payload,
        )

    def create_event(self, event: dict[str, Any]) -> Any:
        return self.request('POST', '/api/v1/events', json_body=event)

    def get_events_by_lowering(self, lowering_id: str) -> list[dict[str, Any]]:
        return self.request(
            'GET', f'/api/v1/events/bylowering/{_quote(lowering_id)}',
            allow_404=True,
        ) or []

    def create_event_aux_data(self, aux_data: dict[str, Any]) -> Any:
        return self.request('POST', '/api/v1/event_aux_data', json_body=aux_data)

    def get_event_templates(self) -> list[dict[str, Any]]:
        return self.request('GET', '/api/v1/event_templates', allow_404=True) or []

    async def listen(
        self,
        client_id: str,
        subs: Sequence[str],
        handler: Callable[[dict[str, Any]], Awaitable[None]],
    ) -> None:
        '''Subscribe to @hapi/nes v2 WebSocket topics and dispatch pub events.'''
        import websockets

        if not self.ws_url:
            raise ValueError('ws_url must be configured to listen for events')

        hello = {
            'type': 'hello',
            'id': client_id,
            'auth': {'headers': self.headers},
            'version': '2',
            'subs': list(subs),
        }
        ping = {'type': 'ping', 'id': client_id}

        async with websockets.connect(self.ws_url) as websocket:
            await websocket.send(json.dumps(hello))

            while True:
                try:
                    msg = json.loads(await websocket.recv())

                    if msg.get('type') == 'ping':
                        logger.debug('Acknowledging ping from server')
                        await websocket.send(json.dumps(ping))
                    elif msg.get('type') == 'pub':
                        await handler(msg)
                    else:
                        logger.debug(
                            'Ignoring message of type %s', msg.get('type'),
                        )
                except websockets.exceptions.ConnectionClosedError:
                    logger.error('The connection to the server was lost')
                    break
                except Exception:
                    logger.exception(
                        'An exception occurred while processing a message',
                    )
