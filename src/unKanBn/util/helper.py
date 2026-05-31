from datetime import datetime, timezone
import json


def _get_count(obj):
    if obj is None:
        return 0
    if isinstance(obj, list):
        return len(obj)
    return 1


def create_success_envelope(data, message="Request was successful", code=200):
    #get the timestamp
    timestamp = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')
    #return the success envelope
    return json.dumps({
        "success": True,
        "code": code,
        "message": message,
        "metadata": {
            "timestamp": timestamp,
            "count": _get_count(data)
        },
        "data": data,
    }, indent=4, default=str)


def create_error_envelope(error_data):
    #get the timestamp
    timestamp = datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')

    #get the error data
    title = error_data.get('message', 'An error occurred')
    inner_data = error_data.get('data', {})
    code = inner_data.get('httpStatus', 500)
    #return the error envelope
    return json.dumps({
        "success": False,
        "code": code,
        "message": title,
        "metadata": {
            "timestamp": timestamp,
            "count": 0
        },
        "data": inner_data,
    }, indent=4, default=str)