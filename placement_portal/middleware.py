import logging
from time import perf_counter


logger = logging.getLogger("placement_portal.request_timing")


class RequestTimingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = perf_counter()

        response = self.get_response(request)

        duration_ms = (perf_counter() - start_time) * 1000

        timing_metric = f"django;dur={duration_ms:.2f}"
        existing_timing = response.get("Server-Timing")

        if existing_timing:
            response["Server-Timing"] = (
                f"{existing_timing}, {timing_metric}"
            )
        else:
            response["Server-Timing"] = timing_metric

        logger.info(
            "%s %s | status=%s | duration=%.2f ms",
            request.method,
            request.path,
            response.status_code,
            duration_ms,
        )

        return response