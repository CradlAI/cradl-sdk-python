import json

import pytest
import requests
from cradl.response import BadRequest, NotFound, decode_response


def _response(status_code, body, content_type='application/json'):
    response = requests.Response()
    response.status_code = status_code
    response._content = body.encode()
    response.headers['Content-Type'] = content_type
    response.url = 'https://auth.example.com/oauth2/token'
    return response


@pytest.mark.parametrize('status_code,error', [(400, BadRequest), (404, NotFound)])
def test_an_error_takes_its_message_from_a_json_body(status_code, error):
    with pytest.raises(error, match='Invalid splitConfig'):
        decode_response(_response(status_code, json.dumps({'message': 'Invalid splitConfig'})))


@pytest.mark.parametrize('status_code,error', [(400, BadRequest), (404, NotFound)])
def test_an_error_whose_body_is_plain_text_has_it_as_its_message(status_code, error):
    with pytest.raises(error, match='not_found'):
        decode_response(_response(status_code, 'not_found', 'text/plain; charset=utf-8'))


def test_a_bad_request_whose_body_is_empty_is_a_bad_request():
    with pytest.raises(BadRequest):
        decode_response(_response(400, '', 'text/plain'))


@pytest.mark.parametrize('body', ['', '<html>Bad Gateway</html>', json.dumps(['not', 'an', 'object'])])
def test_another_error_whose_body_has_no_message_is_an_http_error_with_its_status(body):
    with pytest.raises(requests.HTTPError) as raised:
        decode_response(_response(502, body, 'text/html'))
    assert raised.value.response.status_code == 502
