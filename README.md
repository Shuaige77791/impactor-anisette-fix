# Impactor patched build (Anisette HTTP headers fix)

Builds a Windows x64 executable of [CLARATION/Impactor](https://github.com/CLARATION/Impactor)
v2.7.3 (MIT / MPL-2.0) with a local patch so GrandSlam login requests include the
Anisette HTTP headers (`X-Apple-I-MD`, `X-Apple-I-MD-M`, `X-Apple-I-MD-RINFO`,
`X-Apple-I-MD-LU`, `X-Mme-Device-Id`, `X-Apple-I-Client-Time`, ...).

Without those headers Apple's `gsa.apple.com/grandslam/GsService2` currently answers
`HTTP 503 Service Temporarily Unavailable` to Impactor's login requests. With them it
returns the normal plist response (HTTP 200).

The artifact is an unsigned development build for personal use only.
