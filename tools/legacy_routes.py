"""Former pest-service URLs reported by Search Console and verified 404 on 2026-12-01.

The trailing slash tells build.py to emit an index.html inside that directory.
Use the existing redirect_stub renderer so production canonicals and preview
navigation retain the same behavior as the repaired rodent-removal address.
"""

LEGACY_DIRECTORY_REDIRECTS = {
    "spider-control/": "/services/spider-control.html",
    "cricket-control/": "/services/cricket-control.html",
    "cockroach-control/": "/services/cockroach-control.html",
    "rodent-exclusion/": "/services/rodent-exclusion.html",
    "misting-systems/": "/services/mosquito-misting.html",
    "faqs/": "/faq.html",
    "insect-control/": "/services/pest-control.html",
    "contact/pest-control-services-service-area/point-venture-tx/": "/locations/point-venture.html",
    "contact/pest-control-services-service-area/austin-tx/": "/locations/austin.html",
    "contact/pest-control-services-service-area/bear-creek-tx/": "/locations/bear-creek.html",
    "contact/pest-control-services-service-area/canyon-lake-tx/": "/locations/canyon-lake.html",
    "contact/pest-control-services-service-area/johnson-city-tx/": "/locations/johnson-city.html",
    "contact/pest-control-services-service-area/dripping-springs-tx/": "/locations/dripping-springs.html",
    "contact/pest-control-services-service-area/buda-tx/": "/locations/buda.html",
}
