# API Rate Limit Policy

## Limits

Free Plan:
100 requests per minute

Business Plan:
1000 requests per minute

Enterprise Plan:
Custom limits

## Exceeding Limits

Requests exceeding limits return HTTP 429.

## Recommendations

Implement retry logic and exponential backoff.