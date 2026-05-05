from mitmproxy import http

ROUTES = {
    # https://prenotami.esteri.it/bundles/jquery?v=8Oos0avDZyPg-cbyVzvkIfERIE1DGSe3sRQdCSYrgEQ1
    "prenotami.esteri.it/bundles/jquery": {
        "file": "jquery.js",
        "content_type": "application/javascript"
    },
    # https://prenotami.esteri.it/bundles/bootstrap?v=M4Nk6kIOwMFflsEKET0iPL9i5YBqbzMzvUOrd8gyCnw1
    "prenotami.esteri.it/bundles/bootstrap": {
        "file": "bootstrap.js",
        "content_type": "application/javascript"
    },
    # https://prenotami.esteri.it/Content/css/loader.css
    "prenotami.esteri.it/Content/css/loader": {
        "file": "loader.css",
        "content_type": "text/css"
    },
    # https://prenotami.esteri.it/Content/Stylesheets/Timeline/Timeline.css?v=20211006
    "Content/Stylesheets/Timeline/Timeline.css": {
        "file": "Timeline.css",
        "content_type": "text/css"
    },
    # https://prenotami.esteri.it/bundles/datetimepicker?v=RLDnjtXVYi-0zcqORqSX0L9-a2wTOCEvIwUKxTLpxuw1
    "prenotami.esteri.it/bundles/datetimepicker": {
        "file": "datetimepicker.js",
        "content_type": "application/javascript"
    },
    # https://prenotami.esteri.it/Content/js/Calendar/CalendarTemplates.js
    "Content/js/Calendar/CalendarTemplates": {
        "file": "CalendarTemplates.js",
        "content_type": "application/javascript"
    },
    # https://prenotami.esteri.it/Content/js/Calendar/ManageCalendar.js
    "Content/js/Calendar/ManageCalendar": {
        "file": "ManageCalendar.js",
        "content_type": "application/javascript"
    },
    # https://prenotami.esteri.it/Content/js/Calendar/Timeline.js
    "Content/js/Calendar/Timeline": {
        "file": "Timeline.js",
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
    with open('mocks/' + config["file"], "rb") as f:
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