from mitmproxy import http

ROUTES = {
    # JS
    "prenotami.esteri.it/bundles/jquery": {
        "file": "jquery.js",
        "content_type": "application/javascript"
    },
    "prenotami.esteri.it/bundles/bootstrap": {
        "file": "bootstrap.js",
        "content_type": "application/javascript"
    },

    # API
    "prenotami.esteri.it/Services/GetBookingTypes": {
        "file": "booking_types.json",
        "content_type": "application/json"
    }
}

CACHE = {}

# carrega tudo em memória
for key, config in ROUTES.items():
    with open(config["file"], "rb") as f:
        CACHE[key] = {
            "content": f.read(),
            "content_type": config["content_type"]
        }

def request(flow: http.HTTPFlow):
    url = flow.request.pretty_url

    for target, data in CACHE.items():
        if target in url:
            print("INTERCEPTED:", url)

            flow.response = http.Response.make(
                200,
                data["content"],
                {
                    "Content-Type": data["content_type"] + "; charset=utf-8",
                    "Cache-Control": "max-age=31536000, immutable",
                    "Access-Control-Allow-Origin": "*"
                }
            )
            return