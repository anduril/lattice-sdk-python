# Changelog

## [5.6.0] - 2026-12-14
### Added
- **`tasks.create_task`** — new optional `suppress_delivery` parameter (sync and async) that stores a task with `STATUS_SENT` without delivering it, useful for reporting a task the assignee already holds.
- **`Mode5.mode5nationality`** — new optional field of the new `Mode5Mode5Nationality` type identifying the nationality or alliance in a Mode 5 interrogation response.

### Changed
- **`objects.get_object`** — HTTP 507 responses now raise `InsufficientStorageError` when the object exceeds the node's size limit and can't be pulled; docs now describe configurable object size limits up to 100 GiB.
- **OAuth token requests** — `oauth.get_token` no longer attaches the bearer token's Authorization header to the token request.
- **`server` validation** — `Lattice` and `AsyncLattice` now raise a `ValueError` when `server` contains characters other than letters, digits, `-`, `.`, `_` and `~`.

## [5.5.0] - 2026-11-09
### Added
- **`Sensor.camera_configuration`** — new optional field of the new `CameraConfiguration` type that describes a camera sensor's zoom state through an optional `zoom_percentage`, where 0 is fully zoomed out and 100 is fully zoomed in.

### Changed
- **SDK telemetry headers** — requests now send `X-Codegen-Language`, `X-Codegen-Runtime`, `X-Codegen-Platform` and `X-Codegen-SDK-Name` instead of the `X-Fern-*` equivalents, and no longer send an SDK version header.
- **SDK logger name** — the built-in console logger now uses the `anduril.lattice.sdk` logger name instead of `fern`, so update any logging configuration that targets `fern` to target `anduril.lattice.sdk`.
- **`ingressId`** — documentation on video ingress stream methods now states that only letters, digits, `.`, `_`, `-` and `/` are accepted.

## [5.4.0] - 2026-10-30
### Added
- **`tasks.send_manual_control_frame`** — new sync and async method that sends a single manual control frame (e.g. joystick input) to an executing manual control task, identified by `session_epoch_micros` with an optional `sequence` and `specification`.
- **`ConflictError`** — new error class raised on HTTP 409 responses, for example when a manual control frame belongs to a stale session.
- **`ManualControlFrameResponse`** — new type returned when Lattice accepts a manual control frame.

## [5.3.0] - 2026-10-27
### Added
- **`TaskStatus.end_time`** — new optional field recording the time the task finished execution.
- **`get_keepalive_proxy_mounts` / `get_async_keepalive_proxy_mounts`** — new helpers that build httpx proxy mounts from `HTTP(S)_PROXY`, `ALL_PROXY` and `NO_PROXY` with TCP keepalive socket options applied.

### Changed
- **`retry-after-ms` handling** — the header is now honored when computing retry delays, where it was previously ignored, and non-positive, non-finite or invalid values fall back to `retry-after`.
- **Path parameter validation** — path parameter values of "." or ".." now raise a `ValueError` instead of silently altering the request path.

### Fixed
- **`update_forward_refs`** — now passes the provided local namespace when rebuilding models under Pydantic v2.

## [5.2.0] - 2026-10-16
### Added
- **`async_token`** — new optional parameter on `AsyncLattice` accepting an async callable returning a bearer token, for token acquisition that involves async I/O.
- **`retry_remote_protocol_errors`** — new `RequestOptions` field to opt into retrying ambiguous server disconnects and incomplete responses (defaults to `False`).
- **`TaskStatus.last_update_time`** — new optional field recording the last time the task status changed, guarding against out-of-order updates.

### Changed
- **`httpx.RemoteProtocolError` retries** — are no longer automatic; such errors now re-raise by default unless `retry_remote_protocol_errors` is enabled, since the server may have already applied the request.
- **Header handling** — request headers are now merged case-insensitively so a later variant (e.g. `x-api-key`) replaces an earlier one instead of producing duplicates.

## [5.1.0] - 2026-09-15

### Added
- **`ExecutionConstraints`** — new type with `startAfter` and `completeBefore` fields describing when an agent may execute a task after delivery.
- **`execution_constraints`** — new optional parameter on task creation clients and a new field on the `Task` response model.

### Changed
- **Documentation** — reference camelCase field names (`nextPageToken`, `ingressId`, `mpegTs`, `sessionId`, `pageSize`) instead of snake_case.

## [5.0.0] - 2026-09-04

### Breaking Changes
- **`VideoClient` / `AsyncVideoClient`** — the nested `client.video.video.*` namespace was removed; call stream methods directly on `client.video` (e.g. `client.video.list_egress_streams()`).
- **`RawVideoClient` / `AsyncRawVideoClient`** — removed entirely; migrate to the standard video client methods that return parsed responses directly.
- **Video types relocated** — response and stream types such as `CreateEgressStreamResponse`, `CreateIngressStreamResponse`, `IngressStream`, `EgressStream`, and `IngressStreamStatus` moved from `anduril.video.types` to the top-level `anduril.types`; update imports accordingly.

### Added
- **Video streaming types** — `IngressStream`, `EgressStream`, `RtspSettings`, `SrtSettings`, `MpegTsSettings`/`MpegTsIngress`, and their create/get/list/delete response types are now exported from the top-level `anduril` and `anduril.types` namespaces.
- **Video stream methods** — `list`, `create`, `get`, and `delete` operations for both egress and ingress streams (supporting RTSP, SRT, and MPEG-TS settings) are available on the video client.
- **Typed error responses** — video stream operations now return typed errors including `BadRequestError`, `UnauthorizedError`, `NotFoundError`, `ConflictError`, and `InternalServerError`.
- **`PlatformSubcomponents`** — new model describing a platform group composed of subcomponent entities, exposed via the new optional `platformSubcomponents` field on `GroupDetails`.
- **`requireAcknowledgement`** — optional field on `DeliveryConstraints` requiring agent receipt confirmation, plus the new `DELIVERY_ERROR_CODE_NOT_ACKNOWLEDGED` value on `DeliveryErrorCode`.

### Changed
- **`CreateIngressStreamResponse.mpeg_ts`** — documentation clarified that MPEG-TS ingress is supported only at the edge in closed networks and may be disabled in cloud deployments.

## [4.30.0] - 2026-09-03

**Added**

- client.video — new namespace with VideoClient and AsyncVideoClient for managing Lattice live video streams.
- Ingress and egress stream operations — list, create, get, and delete methods for both ingress and egress streams.
- RawVideoClient and AsyncRawVideoClient — low-level clients offering typed HTTP responses for the video streaming API.
- Stream transport settings — support for RTSP, SRT, and MPEG-TS via new stream, transport, and settings models (e.g. IngressStream, EgressStream, RtspSettings, SrtSettings, MpegTsSettings).
- Video error and response types — structured errors (BadRequestError, NotFoundError, ConflictError, ServiceUnavailableError, GoogleRpcStatus, GoogleProtobufAny) and request/response models for all stream operations.

## [4.29.1] - 2026-08-21

## [4.29.0] - 2026-08-20

## [4.28.0] - 2026-08-18

## [4.27.0] - 2026-08-12

## [4.26.0] - 2026-08-11

## [4.25.0] - 2026-08-03
### Added
- **`quote_path_param`** — new helper in `core.jsonable_encoder` that percent-encodes path parameter values so values containing `/` or `..` cannot change which endpoint a request resolves to.

## [4.24.0] - 2026-07-29

## [4.23.0] - 2026-07-22

## [4.22.0] - 2026-07-21
### Added
- **`kinematics`** — new optional field on entity publish methods and the `Entity` model for higher-granularity kinematics data, preferred for Track Entities and mutually exclusive with `location`/`location_uncertainty`.
- **`Kinematics`, `KinematicsGeodetic`, `KinematicsGeocentric`** — new types for representing entity kinematics in geodetic (WGS84/ENU) and geocentric (ECEF) reference frames.
- **`Altitude`** — new altitude type with reference variants (`AltitudeAboveGroundLevel`, `AltitudeAboveWgs84Ellipsoid`, `AltitudeAboveSeaFloor`, and others) plus `AltitudeProvenance` and `AltitudeProvenanceSourceType`.
- **`LocationGeodetic`, `LocationGeocentricEcef`** — new location measurement types for WGS84 and ECEF frames.
- **`Vec3`, `TMat3`** — new math primitive types for 3D vectors and symmetric covariance matrices.

## [4.21.0] - 2026-07-16

