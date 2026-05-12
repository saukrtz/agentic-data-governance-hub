import time

def log_observability(span_name, status="OK"):
    timestamp = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    print(f"  [OTEL] Span: {span_name} | Status: {status} | Timestamp: {timestamp}")
