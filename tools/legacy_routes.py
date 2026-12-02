"""Former pest-service URLs verified 404 during December 2026 live checks.

The trailing slash tells build.py to emit an index.html inside that directory.
Use the existing redirect_stub renderer so production canonicals and preview
navigation retain the same behavior as the repaired rodent-removal address.
"""

LEGACY_DIRECTORY_REDIRECTS = {
    # These services already had .html aliases, but their slash-ending URLs
    # still returned 404 on production (verified 2026-12-02).
    "ant-control/": "/services/ant-control.html",
    "scorpion-control/": "/services/scorpion-control.html",
    "flea-control/": "/services/flea-tick-control.html",
    "tick-control/": "/services/flea-tick-control.html",
    "rodent-control/": "/services/rodent-removal.html",
    "wildlife-live-trapping/": "/services/wildlife-live-trapping.html",
    "general-pest-control/": "/services/pest-control.html",
    "pest-control/": "/services/pest-control.html",
    "mosquito-misting-systems/": "/services/mosquito-misting.html",
    "mosquito-control/": "/services/mosquito-misting.html",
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
