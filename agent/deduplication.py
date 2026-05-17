import hashlib

recent_incidents = set()


def is_duplicate(log):

    fingerprint = hashlib.md5(
        log.encode()
    ).hexdigest()

    if fingerprint in recent_incidents:
        return True

    recent_incidents.add(fingerprint)

    return False
