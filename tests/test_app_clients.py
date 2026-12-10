import random

import pytest
from cradl.client import Client

from . import service, util


@pytest.mark.skip(reason='This resource is currently not intended for use with the new API')
@pytest.mark.parametrize('name_and_description', util.name_and_description_combinations())
def test_create_app_client(client: Client, name_and_description):
    response = client.create_app_client(role_ids=[service.create_role_id()], **name_and_description)
    assert_app_client(response)


def test_create_app_client_sends_what_it_is_given(client: Client, monkeypatch):
    """
    Always with a secret: login, logout and callback urls, and public app clients, are gone. App clients aren't in the
    API's public specification, so the mock API doesn't have them: the request is recorded instead of sent.
    """
    sent = []

    def record(requests_fn, path, body=None, params=None, **kwargs):
        sent.append((requests_fn.__name__.upper(), path, body, params))
        return {}
    monkeypatch.setattr(client, '_make_request', record)
    role_id = service.create_role_id()
    client.create_app_client(name='Integration', role_ids=[role_id])
    body = {'name': 'Integration', 'roleIds': [role_id], 'generateSecret': True}
    assert sent == [('POST', '/appClients', body, None)]


@pytest.mark.skip(reason='This resource is currently not intended to use in the new API')
def test_list_app_clients(client: Client):
    response = client.list_app_clients()
    assert 'appClients' in response, 'Missing appClients in response'


@pytest.mark.skip(reason='This resource is currently not intended to use in the new API')
@pytest.mark.parametrize('max_results,next_token', [
    (random.randint(1, 100), None),
    (random.randint(1, 100), 'foo'),
    (None, None),
])
def test_list_app_clients_with_pagination(client: Client, max_results, next_token):
    response = client.list_app_clients(max_results=max_results, next_token=next_token)
    assert 'appClients' in response, 'Missing appClients in response'
    assert 'nextToken' in response, 'Missing nextToken in response'


@pytest.mark.skip(reason='This resource is currently not intended to use in the new API')
def test_delete_app_client(client: Client):
    app_client_id = service.create_app_client_id()
    response = client.delete_app_client(app_client_id)
    assert_app_client(response)


@pytest.mark.skip(reason='This resource is currently not intended to use in the new API')
@pytest.mark.parametrize('name_and_description', util.name_and_description_combinations(at_least_one=True))
def test_update_app_client(client: Client, name_and_description):
    response = client.update_app_client(
        app_client_id=service.create_app_client_id(),
        role_ids=[service.create_role_id()],
        **name_and_description,
    )
    assert_app_client(response)


def assert_app_client(response):
    assert 'appClientId' in response, 'Missing appClientId in response'
    assert 'name' in response, 'Missing name in response'
    assert 'description' in response, 'Missing description in response'


@pytest.mark.skip(reason='This resource is currently not intended to use in the new API')
def test_get_app_client(client: Client):
    app_client_id = service.create_app_client_id()
    response = client.get_app_client(app_client_id)
    assert_app_client(response)
