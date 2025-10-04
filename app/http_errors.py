from fastapi import HTTPException, status


def fast_error(status_code: status, error_type: str, *args: str, **kwargs):
    return HTTPException(
        status_code=status_code,
        detail=[{
            'type': error_type,
            'params': args,
            **kwargs
        }]
    )


auth_error = fast_error(status.HTTP_401_UNAUTHORIZED, 'invalid_credentials')
