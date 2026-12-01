"""Verified significant revisions for non-article sitemap pages."""

# These are fixed content-revision dates, never the build or deployment date.
# Commit f997b7e (2026-12-01) changed the homepage heading, added local
# planning guidance, and substantially revised the mosquito service content.
# Update a date only when the corresponding page changes significantly.
PAGE_REVISIONS = {
    "/": "2026-12-01",
    "/locations/buda.html": "2026-12-01",
    "/locations/kyle.html": "2026-12-01",
    "/locations/san-marcos.html": "2026-12-01",
    "/services/mosquito-misting.html": "2026-12-01",
    # Expanded treatment/visit guidance in the December 1 follow-up.
    "/services/ant-control.html": "2026-12-01",
}
