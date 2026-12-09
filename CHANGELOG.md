# Changelog

## Version 0.6.10 - 2026-12-09

- An error response whose body isn't JSON, such as Kinde's plain text `not_found` for an unknown app client, raises the error for its status (`BadRequest` for a 400, `NotFound` for a 404, else `requests.HTTPError`) with the body as its message, instead of a `JSONDecodeError` without the status

## Version 0.6.9 - 2026-11-09

- `agent_id` in `create_action`, `create_hook`, `create_model` and `create_validation`: the resource belongs to that agent from the start
- `resource_ids` in `create_agent` and `update_agent` is deprecated, and warns: create the resources with `agent_id` instead
- Update development dependencies (mypy 2.4.1, pytest 9.2.0) and `astral-sh/setup-uv` 10.3.3 in CI

## Version 0.6.8 - 2026-10-26

- Update dependencies to resolve Dependabot security alerts
- Require `requests>=2.33.0` to exclude versions with known vulnerabilities
- Drop tox and `poetry.lock`; use uv and `uv.lock` for development, CI and publishing
- Publish to PyPI with trusted publishing

## Version 0.6.7 - 2026-09-14

- Fix error handling for TooManyRequests and Forbidden errors

## Version 0.6.6 - 2026-04-22

- Get predictions with correct output format in `create_prediction` and `get_prediction`

## Version 0.6.5 - 2026-04-21

- Get predictions if needed from fileserver for `create_prediction` and `get_prediction`

## Version 0.6.4 - 2026-04-20

- Bugfix for backoff in credentials

## Version 0.6.3 - 2026-03-03

- Bugfix for Kinde claims check

## Version 0.6.2 - 2026-02-25

- Add retry when auth endpoint does not provide scopes

## Version 0.6.1 - 2026-02-23

- Add exponential backoff to calls toward the auth endpoint

## Version 0.6.0 - 2026-01-27

- Add update_validation method
- Add get_validation_task method
- Add update_agent_run method
- Add create_hook_run method
- Add update_hook_run method
- Add update_action_run method
- Change input parameter name from validation_task_id to task_id in update_validation_task method

## Version 0.5.0 - 2026-01-16

- Add access_token and access_token_expiration as input arguments to Credentials constructor

## Version 0.4.10 - 2025-11-24

- Add get_agent_statistics method

## Version 0.4.9 - 2025-11-18

- Add delete_agent_run method

## Version 0.4.8 - 2025-11-17

- Add delete_validation method

## Version 0.4.7 - 2025-11-14

- Add create_action_run method

## Version 0.4.6 - 2025-10-17

- Add documentRetentionInDays to update_organization
- Add methods create_role, update_role and delete_role

## Version 0.4.2 - 2025-08-14

- Do not discard documents based on their content type

## Version 0.2.0 - 2025-07-02

- Updated access token generation code to work with new IdP

## Version 0.1.0 - 2025-07-02

- Initial release
