"""Settings that are the same on every machine. Secrets come from the server's config instead."""

# Staff tools (creating parcels, changing their status) need this key in the X-Staff-Key header.
# The server sets its own STAFF_KEY in the app config; this one is for your machine and tests.
STAFF_KEY = "dev-staff-key"
STAFF_HEADER = "X-Staff-Key"

SUPPORT_EMAIL = "support@swiftparcel.bh"
SUPPORT_PHONE = "+973 1700 4400"
