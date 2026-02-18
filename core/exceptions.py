import logging
from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status

logger = logging.getLogger(__name__)


def custom_exception_handler(exc, context):
    """
    Custom exception handler for all DRF exceptions.
    Ensures consistent error response format across all APIs.
    """
    
    # Call the default DRF exception handler first
    response = exception_handler(exc, context)

    if response is not None:
        # DRF handled the exception
        error_response = {
            'success': False,
            'error': {
                'message': str(response.data),
                'code': response.status_code,
                'type': exc.__class__.__name__
            }
        }
        
        # Log the error
        logger.warning(
            f"API Error: {exc.__class__.__name__} - {response.data}",
            extra={
                'path': context['request'].path,
                'method': context['request'].method,
            }
        )
        
        response.data = error_response
        return response
    
    # Unhandled exceptions (500 errors)
    logger.error(
        f"Unhandled Exception: {exc.__class__.__name__} - {str(exc)}",
        exc_info=True,
        extra={
            'path': context['request'].path,
            'method': context['request'].method,
        }
    )
    
    error_response = {
        'success': False,
        'error': {
            'message': 'An internal server error occurred',
            'code': 500,
            'type': exc.__class__.__name__
        }
    }
    
    return Response(error_response, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
