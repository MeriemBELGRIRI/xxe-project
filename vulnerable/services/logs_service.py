logs = []

def save_log(event, xml, result):
    logs.append({
        "event": event,
        "xml": xml,
        "result": result
    })

def get_logs():
    return logs
