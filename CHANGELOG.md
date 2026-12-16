# Changelog

## 0.8.0 (2026-12-15)

### Features

* Return total, page and limit from postcodes

### Bug Fixes

* Keep the HTTPX exception as the cause of TransportError
* Raise RateLimitError for a 503 with no API code

## 0.7.0 (2026-12-14)

### Features

* Export C# code samples, SERP records and LicenseeUpdate
* Add the SERP Canada record and the serp key dataset flag

## 0.6.2 (2026-12-11)

### Miscellaneous

* Example updates only; no change to the library

## 0.6.1 (2026-12-08)

### Bug Fixes

* Read an absent aliased list as an empty list
* Read missing response fields as None or empty list
* Address the review of atlas#1224
* Close the standard 2 gaps in Python and TypeScript

## 0.6.0 (2026-12-04)

### Features

* Email and phone test values across specs, SDKs, docs and skills

## 0.5.1 (2026-12-04)

### Bug Fixes

* Export the SDK audit spec fixes

## 0.5.0 (2026-12-03)

### Features

* Accept True and False for on/off flags such as remove_organisation

### Bug Fixes

* Python SDK findings from the 2026-12-02 SDK audit
* Regenerate from the spec, UK suggestion first in hits

## 0.4.0 (2026-11-26)

### Features

* Take the licensee list starting_after as a string
* Send credentials as Authorization: Bearer

### Bug Fixes

* Accept dependency ranges for httpx and pydantic
* Publish from release tags, ranged deps, lenient responses, Bearer credentials
* Warn instead of raising when a result breaks the spec

## 0.3.0 (2026-11-23)

### Features

* Add remove_organisation to postcode, address, resolve and cleanse calls
* Add the Python version to the User-Agent

## 0.2.2 (2026-11-20)

### Documentation

* Describe the Management Key config round trip in the SDK live suites

## 0.2.1 (2026-11-13)

### Bug Fixes

* Update dependencies

## 0.2.0 (2026-10-22)

### Bug Fixes

* Type licensee fields and `daily.limit` as always present, matching what the API returns

## 0.1.1 (2026-10-14)

### Bug Fixes

* Update dependencies

## 0.1.0 (2026-10-12)

### Features

* Typed Python client for every Ideal Postcodes API operation, with pydantic response models
* Address lookup and key management clients
* Validate every input before sending a request
* Accept new enum values and datasets without an upgrade
* Include API error messages in exceptions and expose `ProtocolError.result`
* Identify the SDK in the `User-Agent` header
