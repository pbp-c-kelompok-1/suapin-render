from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class AnonymousScanRateThrottle(AnonRateThrottle):
    """Limit unauthenticated calls to the paid AI image-analysis endpoint."""

    rate = '10/hour'


class AuthenticatedScanRateThrottle(UserRateThrottle):
    """Keep authenticated scan traffic bounded per account."""

    rate = '60/hour'
