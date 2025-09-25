import time

class TiempoRequestMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
    def __call__(self, request):
        t0 = time.time()
        resp = self.get_response(request)
        resp["X-Total-Processing-ms"] = str(int((time.time() - t0) * 1000))
        return resp
